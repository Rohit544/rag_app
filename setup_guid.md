# Detailed Setup Guide 📖

This guide provides step-by-step instructions for setting up the RAG Chat App on different platforms.

## Table of Contents
- [Linux Setup](#linux-setup)
- [macOS Setup](#macos-setup)
- [Windows Setup](#windows-setup)
- [Docker Setup](#docker-setup)
- [Troubleshooting](#troubleshooting)

---

## Linux Setup

### Prerequisites Installation

#### Ubuntu/Debian
```bash
# Update package list
sudo apt update

# Install Python and pip
sudo apt install python3 python3-pip python3-venv

# Install Flutter dependencies
sudo apt install curl git unzip xz-utils zip libglu1-mesa

# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh
```

#### openSUSE
```bash
# Install Python
sudo zypper install python3 python3-pip

# Install Flutter dependencies
sudo zypper install curl git unzip xz-utils

# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh
```

### Flutter Installation (Linux)
```bash
# Download Flutter
cd ~
git clone https://github.com/flutter/flutter.git -b stable

# Add Flutter to PATH
echo 'export PATH="$PATH:$HOME/flutter/bin"' >> ~/.bashrc
source ~/.bashrc

# Verify installation
flutter doctor
```

### Project Setup
```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/rag-chat-app.git
cd rag-chat-app

# Backend setup
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Pull Ollama models
ollama pull gemma2:2b
ollama pull nomic-embed-text

# Frontend setup
cd ../frontend
flutter pub get

# Run the app
cd ..
chmod +x start.sh
./start.sh
```

---

## macOS Setup

### Prerequisites Installation

```bash
# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python

# Install Ollama
brew install ollama

# Start Ollama service
brew services start ollama
```

### Flutter Installation (macOS)
```bash
# Download Flutter
cd ~
git clone https://github.com/flutter/flutter.git -b stable

# Add Flutter to PATH (for zsh)
echo 'export PATH="$PATH:$HOME/flutter/bin"' >> ~/.zshrc
source ~/.zshrc

# Or for bash
echo 'export PATH="$PATH:$HOME/flutter/bin"' >> ~/.bash_profile
source ~/.bash_profile

# Verify installation
flutter doctor
```

### Project Setup
```bash
# Clone and setup (same as Linux)
git clone https://github.com/YOUR_USERNAME/rag-chat-app.git
cd rag-chat-app

# Backend
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Models
ollama pull gemma2:2b
ollama pull nomic-embed-text

# Frontend
cd ../frontend
flutter pub get

# Run
cd ..
chmod +x start.sh
./start.sh
```

---

## Windows Setup

### Prerequisites Installation

1. **Python:**
   - Download from [python.org](https://www.python.org/downloads/)
   - ✅ Check "Add Python to PATH" during installation

2. **Git:**
   - Download from [git-scm.com](https://git-scm.com/downloads)

3. **Ollama:**
   - Download from [ollama.com](https://ollama.com/download)
   - Install and run Ollama

4. **Flutter:**
   - Download Flutter SDK from [docs.flutter.dev](https://docs.flutter.dev/get-started/install/windows)
   - Extract to `C:\src\flutter`
   - Add `C:\src\flutter\bin` to PATH

### Project Setup (PowerShell)

```powershell
# Clone repository
git clone https://github.com/YOUR_USERNAME/rag-chat-app.git
cd rag-chat-app

# Backend setup
cd backend
python -m venv venv
.\venv\Scripts\Activate
pip install -r requirements.txt

# Pull models
ollama pull gemma2:2b
ollama pull nomic-embed-text

# Frontend setup
cd ..\frontend
flutter pub get
```

### Running on Windows

**Terminal 1 - Backend:**
```powershell
cd backend
.\venv\Scripts\Activate
python main.py
```

**Terminal 2 - Frontend:**
```powershell
cd frontend
flutter run -d chrome
```

---

## Docker Setup

### Using Docker Compose

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  ollama:
    image: ollama/ollama:latest
    ports:
      - "11434:11434"
    volumes:
      - ollama_data:/root/.ollama
    restart: unless-stopped

  backend:
    build: ./backend
    ports:
      - "8000:8000"
    depends_on:
      - ollama
    environment:
      - OLLAMA_HOST=ollama:11434
    volumes:
      - ./backend:/app
      - backend_data:/app/chroma_db
    restart: unless-stopped

  frontend:
    build: ./frontend
    ports:
      - "8080:80"
    depends_on:
      - backend
    restart: unless-stopped

volumes:
  ollama_data:
  backend_data:
```

### Run with Docker
```bash
# Build and start
docker-compose up -d

# Pull models (first time only)
docker exec -it rag-chat-app_ollama_1 ollama pull gemma2:2b
docker exec -it rag-chat-app_ollama_1 ollama pull nomic-embed-text

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

---

## Troubleshooting

### Backend Issues

**1. Port 8000 already in use**
```bash
# Find process using port 8000
lsof -i :8000  # Linux/Mac
netstat -ano | findstr :8000  # Windows

# Kill the process or change port in main.py
```

**2. Module not found errors**
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**3. Ollama connection issues**
```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# Restart Ollama
# Linux/Mac:
killall ollama
ollama serve

# Windows:
# Restart Ollama from system tray
```

### Frontend Issues

**1. Flutter not found**
```bash
# Verify Flutter installation
flutter doctor

# Update Flutter
flutter upgrade
```

**2. Dependencies issues**
```bash
# Clean and reinstall
flutter clean
flutter pub get
```

**3. Connection to backend fails**
```dart
// Edit lib/services/api_service.dart
// For Android Emulator:
static const String baseUrl = 'http://10.0.2.2:8000';

// For physical device:
static const String baseUrl = 'http://YOUR_IP:8000';
```

### Model Issues

**1. Model too large / download timeout**
```bash
# Use smaller models
ollama pull phi3  # 2.3GB instead of 4.7GB

# Update main.py
llm = OllamaLLM(model="phi3")
```

**2. Model not loading**
```bash
# Verify models are installed
ollama list

# Re-pull if needed
ollama pull gemma2:2b
```

### Performance Issues

**1. Slow responses**
- Use smaller models (gemma2:2b instead of llama3)
- Reduce chunk size in text splitter
- Pre-warm models: `ollama run gemma2:2b "test"`

**2. High memory usage**
- Close other applications
- Use quantized models
- Reduce max_tokens in model config

---

## Platform-Specific Notes

### Linux
- May need to install `libsqlite3-dev` for ChromaDB
- Use `python3` instead of `python`

### macOS
- M1/M2 Macs: Models run faster with native ARM support
- May need to allow Ollama in Security & Privacy settings

### Windows
- Use PowerShell (not CMD) for better experience
- WSL2 recommended for better compatibility
- Antivirus may slow down model loading

---

## Getting Help

If you encounter issues:
1. Check the [Troubleshooting](#troubleshooting) section
2. Search existing [GitHub Issues](https://github.com/YOUR_USERNAME/rag-chat-app/issues)
3. Create a new issue with:
   - Your OS and versions
   - Error messages
   - Steps to reproduce

---

Happy coding! 🚀