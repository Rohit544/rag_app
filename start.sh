#!/bin/bash

# RAG Chat App - Quick Start Script
# This script starts all required services

echo "🚀 Starting RAG Chat App..."
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if Ollama is installed
if ! command -v ollama &> /dev/null; then
    echo -e "${RED}❌ Ollama is not installed!${NC}"
    echo "Please install Ollama from: https://ollama.com/download"
    exit 1
fi

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python 3 is not installed!${NC}"
    exit 1
fi

# Check if Flutter is installed
if ! command -v flutter &> /dev/null; then
    echo -e "${RED}❌ Flutter is not installed!${NC}"
    echo "Please install Flutter from: https://docs.flutter.dev/get-started/install"
    exit 1
fi

# Function to check if port is in use
check_port() {
    lsof -i:$1 > /dev/null 2>&1
    return $?
}

# Check if required models are installed
echo -e "${YELLOW}📦 Checking Ollama models...${NC}"
if ! ollama list | grep -q "gemma2:2b"; then
    echo -e "${YELLOW}⬇️  Pulling gemma2:2b model (this may take a few minutes)...${NC}"
    ollama pull gemma2:2b
fi

if ! ollama list | grep -q "nomic-embed-text"; then
    echo -e "${YELLOW}⬇️  Pulling nomic-embed-text model...${NC}"
    ollama pull nomic-embed-text
fi

echo -e "${GREEN}✓ Models ready${NC}"
echo ""

# Start Ollama service
echo -e "${YELLOW}🔧 Starting Ollama service...${NC}"
if check_port 11434; then
    echo -e "${GREEN}✓ Ollama already running${NC}"
else
    ollama serve > /tmp/ollama.log 2>&1 &
    sleep 3
    echo -e "${GREEN}✓ Ollama started${NC}"
fi
echo ""

# Start Backend
echo -e "${YELLOW}🐍 Starting FastAPI backend...${NC}"
cd backend

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies if needed
if [ ! -f "venv/.dependencies_installed" ]; then
    echo "Installing Python dependencies..."
    pip install -r requirements.txt > /dev/null 2>&1
    touch venv/.dependencies_installed
fi

# Check if port 8000 is in use
if check_port 8000; then
    echo -e "${RED}❌ Port 8000 is already in use!${NC}"
    echo "Please stop the service using port 8000 or change the port in main.py"
    exit 1
fi

# Start backend
python3 main.py > /tmp/backend.log 2>&1 &
BACKEND_PID=$!
sleep 3

# Check if backend started successfully
if ps -p $BACKEND_PID > /dev/null; then
    echo -e "${GREEN}✓ Backend started on http://localhost:8000${NC}"
else
    echo -e "${RED}❌ Failed to start backend. Check /tmp/backend.log for errors${NC}"
    exit 1
fi

cd ..
echo ""

# Start Frontend
echo -e "${YELLOW}🎨 Starting Flutter frontend...${NC}"
cd frontend

# Install Flutter dependencies if needed
if [ ! -f ".packages" ]; then
    echo "Installing Flutter dependencies..."
    flutter pub get > /dev/null 2>&1
fi

# Check if port 8080 is in use
if check_port 8080; then
    echo -e "${RED}❌ Port 8080 is already in use!${NC}"
    echo "Please stop the service using port 8080"
    exit 1
fi

# Start frontend
flutter run -d web-server --web-port 8080 > /tmp/frontend.log 2>&1 &
FRONTEND_PID=$!
sleep 5

if ps -p $FRONTEND_PID > /dev/null; then
    echo -e "${GREEN}✓ Frontend started on http://localhost:8080${NC}"
else
    echo -e "${RED}❌ Failed to start frontend. Check /tmp/frontend.log for errors${NC}"
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

cd ..
echo ""
echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}✨ RAG Chat App is ready!${NC}"
echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
echo -e "📱 Frontend:  ${YELLOW}http://localhost:8080${NC}"
echo -e "🔧 Backend:   ${YELLOW}http://localhost:8000${NC}"
echo -e "📚 API Docs:  ${YELLOW}http://localhost:8000/docs${NC}"
echo ""
echo -e "Backend PID:  ${BACKEND_PID}"
echo -e "Frontend PID: ${FRONTEND_PID}"
echo ""
echo -e "${YELLOW}Press Ctrl+C to stop all services${NC}"
echo ""

# Save PIDs for cleanup
echo $BACKEND_PID > /tmp/rag_backend.pid
echo $FRONTEND_PID > /tmp/rag_frontend.pid

# Wait for Ctrl+C
trap cleanup EXIT INT TERM

cleanup() {
    echo ""
    echo -e "${YELLOW}🛑 Stopping services...${NC}"
    
    if [ -f /tmp/rag_backend.pid ]; then
        kill $(cat /tmp/rag_backend.pid) 2>/dev/null
        rm /tmp/rag_backend.pid
    fi
    
    if [ -f /tmp/rag_frontend.pid ]; then
        kill $(cat /tmp/rag_frontend.pid) 2>/dev/null
        rm /tmp/rag_frontend.pid
    fi
    
    echo -e "${GREEN}✓ All services stopped${NC}"
    exit 0
}

# Keep script running
wait