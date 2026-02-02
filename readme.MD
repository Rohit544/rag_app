# RAG Chat App 🤖💬

A full-stack Retrieval-Augmented Generation (RAG) chat application built with Flutter (frontend) and FastAPI (backend). Upload documents, PDFs, and images to create your own AI-powered knowledge base!

![RAG Chat App](https://img.shields.io/badge/Flutter-02569B?style=for-the-badge&logo=flutter&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white)

## 🌟 Features

- 💬 **Interactive Chat Interface** - Clean, modern UI built with Flutter
- 📄 **PDF Upload** - Extract text from PDFs and add to knowledge base
- 📝 **Document Support** - Upload .txt and .docx files
- 🖼️ **Image Analysis** - Upload and analyze images with AI (optional)
- 🔍 **Semantic Search** - Powered by ChromaDB vector database
- 🚀 **Fast Responses** - Optimized with lightweight LLM models
- 🌐 **Web Support** - Run in any modern web browser
- 📊 **Document Counter** - Track your knowledge base size

## 🏗️ Architecture

```
┌─────────────────┐      HTTP/REST      ┌──────────────────┐
│                 │ ◄─────────────────► │                  │
│  Flutter Web    │                     │   FastAPI        │
│  Frontend       │                     │   Backend        │
│                 │                     │                  │
└─────────────────┘                     └────────┬─────────┘
                                                 │
                                                 ├─► Ollama (LLM)
                                                 │   - gemma2:2b
                                                 │   - nomic-embed-text
                                                 │
                                                 └─► ChromaDB
                                                     (Vector Store)
```

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.12+** - [Download Python](https://www.python.org/downloads/)
- **Flutter 3.5+** - [Install Flutter](https://docs.flutter.dev/get-started/install)
- **Ollama** - [Install Ollama](https://ollama.com/download)
- **Git** - [Download Git](https://git-scm.com/downloads)

### Platform-Specific Requirements

#### Linux (openSUSE / Ubuntu / Debian)
```bash
# Install system dependencies
sudo zypper install python3 python3-pip  # openSUSE
# OR
sudo apt install python3 python3-pip     # Ubuntu/Debian

# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh
```

#### macOS
```bash
# Install Homebrew if not already installed
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python

# Install Ollama
brew install ollama
```

#### Windows
- Install Python from [python.org](https://www.python.org/downloads/)
- Install Ollama from [ollama.com](https://ollama.com/download)
- Use WSL2 for better compatibility (recommended)

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/rag-chat-app.git
cd rag-chat-app
```

### 2. Backend Setup (Python/FastAPI)

```bash
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt
```

### 3. Install Ollama Models

```bash
# Pull the language model (1.6 GB)
ollama pull gemma2:2b

# Pull the embeddings model (274 MB)
ollama pull nomic-embed-text

# Optional: For image analysis (4.7 GB)
ollama pull llava

# Verify installation
ollama list
```

### 4. Frontend Setup (Flutter)

```bash
cd ../frontend

# Get Flutter dependencies
flutter pub get

# Verify Flutter installation
flutter doctor
```

## 🎮 Running the Application

### Option 1: Run Backend and Frontend Separately

#### Terminal 1 - Start Ollama Service
```bash
ollama serve
```

#### Terminal 2 - Start Backend (FastAPI)
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
python main.py
```

Backend will start at: `http://localhost:8000`

#### Terminal 3 - Start Frontend (Flutter)
```bash
cd frontend
flutter run -d web-server --web-port 8080
```

Frontend will be available at: `http://localhost:8080`

### Option 2: Quick Start Script (Linux/Mac)

```bash
# Make the script executable
chmod +x start.sh

# Run everything at once
./start.sh
```

## 📁 Project Structure

```
rag-chat-app/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── requirements.txt        # Python dependencies
│   ├── chroma_db/             # Vector database storage
│   ├── uploads/               # Uploaded files storage
│   └── add_documents.py       # Script to add sample documents
│
├── frontend/
│   ├── lib/
│   │   ├── main.dart          # Flutter app entry point
│   │   └── services/
│   │       └── api_service.dart  # Backend API client
│   ├── pubspec.yaml           # Flutter dependencies
│   └── web/                   # Web-specific files
│
├── README.md                  # This file
├── .gitignore                 # Git ignore rules
├── start.sh                   # Quick start script
└── LICENSE                    # License file
```

## 🔧 Configuration

### Backend Configuration

Edit `backend/main.py` to customize:

```python
# Change the LLM model
llm = OllamaLLM(model="gemma2:2b")  # Options: gemma2:2b, llama3, phi3

# Change embedding model
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# Change server port
uvicorn.run(app, host="0.0.0.0", port=8000)  # Change 8000 to your port
```

### Frontend Configuration

Edit `frontend/lib/services/api_service.dart`:

```dart
class ApiService {
  // Change backend URL based on your setup
  static const String baseUrl = 'http://localhost:8000';
  
  // For Android Emulator, use: 'http://10.0.2.2:8000'
  // For physical device, use: 'http://YOUR_IP:8000'
}
```

## 📚 API Documentation

Once the backend is running, visit:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Main Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API information |
| `/health` | GET | Health check |
| `/ask` | POST | Ask a question |
| `/upload/pdf` | POST | Upload PDF document |
| `/upload/document` | POST | Upload .txt or .docx |
| `/upload/image` | POST | Upload image |
| `/analyze/image` | POST | Analyze image with AI |
| `/documents` | GET | List all documents in DB |

## 💡 Usage Examples

### 1. Adding Sample Documents

```bash
cd backend
source venv/bin/activate
python add_documents.py
```

### 2. Uploading Documents via API

```bash
# Upload a PDF
curl -X POST "http://localhost:8000/upload/pdf" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@document.pdf"

# Upload a text file
curl -X POST "http://localhost:8000/upload/document" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@document.txt"
```

### 3. Asking Questions

```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "What is Python?"}'
```

## 🐛 Troubleshooting

### Backend Issues

**Problem: `model 'gemma2:2b' not found`**
```bash
# Solution: Pull the model
ollama pull gemma2:2b
```

**Problem: `Ollama model not found (status code: 404)`**
```bash
# Solution: Start Ollama service
ollama serve
```

**Problem: `ModuleNotFoundError`**
```bash
# Solution: Install missing dependencies
pip install -r requirements.txt
```

### Frontend Issues

**Problem: `Connection timeout`**
```dart
// Solution: Increase timeout in api_service.dart
.timeout(const Duration(seconds: 120))
```

**Problem: Can't access from mobile device**
```dart
// Solution: Use your computer's IP instead of localhost
static const String baseUrl = 'http://192.168.x.x:8000';
```

**Problem: CORS errors**
- Backend already has CORS enabled
- Make sure backend is running before starting frontend

## 🎯 Performance Tips

1. **Use smaller models for faster responses:**
   - `gemma2:2b` - Fast, good quality (recommended)
   - `llama3` - Slower but better quality
   - `phi3` - Balanced option

2. **Optimize document chunking:**
   ```python
   text_splitter = RecursiveCharacterTextSplitter(
       chunk_size=500,  # Smaller = faster but less context
       chunk_overlap=50
   )
   ```

3. **Pre-warm the model:**
   ```bash
   ollama run gemma2:2b "Hello"
   ```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **LangChain** - For the RAG framework
- **Ollama** - For local LLM hosting
- **ChromaDB** - For vector database
- **FastAPI** - For the backend framework
- **Flutter** - For the frontend framework

## 📧 Contact

Your Name - [@yourtwitter](https://twitter.com/yourtwitter) - your.email@example.com

Project Link: [https://github.com/YOUR_USERNAME/rag-chat-app](https://github.com/YOUR_USERNAME/rag-chat-app)

## 🗺️ Roadmap

- [ ] Add support for more document types (PDF with images, Word docs with formatting)
- [ ] Implement conversation history persistence
- [ ] Add user authentication
- [ ] Deploy to cloud (Docker + Kubernetes)
- [ ] Mobile app versions (iOS & Android)
- [ ] Multiple language support
- [ ] Voice input/output
- [ ] Export chat history

---

Made with ❤️ by [Your Name]