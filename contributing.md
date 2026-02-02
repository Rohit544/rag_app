# Contributing to RAG Chat App

First off, thank you for considering contributing to RAG Chat App! 🎉

## Code of Conduct

This project and everyone participating in it is governed by respect and professionalism. Please be kind and courteous to other contributors.

## How Can I Contribute?

### 🐛 Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates.

**When submitting a bug report, include:**
- A clear and descriptive title
- Steps to reproduce the behavior
- Expected behavior
- Actual behavior
- Screenshots (if applicable)
- Your environment details:
  - OS (Linux/Mac/Windows)
  - Python version
  - Flutter version
  - Ollama version

### 💡 Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- A clear and descriptive title
- A detailed description of the proposed feature
- Why this enhancement would be useful
- Possible implementation approach (if you have ideas)

### 🔧 Pull Requests

1. **Fork the repo** and create your branch from `main`
2. **Make your changes**
3. **Test your changes thoroughly**
4. **Update documentation** if needed
5. **Write a clear PR description**

#### Branch Naming Convention
- `feature/` - New features (e.g., `feature/add-markdown-support`)
- `bugfix/` - Bug fixes (e.g., `bugfix/fix-upload-timeout`)
- `docs/` - Documentation updates (e.g., `docs/update-readme`)
- `refactor/` - Code refactoring (e.g., `refactor/api-service`)

#### Commit Message Format
```
type(scope): brief description

Detailed explanation (if needed)

Fixes #issue_number
```

Examples:
- `feat(backend): add support for markdown files`
- `fix(frontend): resolve upload timeout issue`
- `docs(readme): update installation instructions`

## Development Setup

### Backend Development

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

### Frontend Development

```bash
cd frontend
flutter pub get
flutter run -d chrome  # or web-server
```

### Code Style

**Python:**
- Follow PEP 8
- Use type hints
- Add docstrings to functions
- Keep functions focused and small

**Flutter/Dart:**
- Follow Dart style guide
- Use meaningful variable names
- Add comments for complex logic
- Format code with `flutter format`

## Testing

Before submitting a PR:

1. **Test backend endpoints:**
   ```bash
   curl http://localhost:8000/health
   ```

2. **Test frontend:**
   - Upload a document
   - Ask questions
   - Check for errors in console

3. **Test different platforms:**
   - Web browser
   - Mobile (if applicable)

## Documentation

If you're adding new features:
- Update README.md
- Add API documentation
- Include usage examples
- Update comments in code

## Project Structure

```
rag-chat-app/
├── backend/          # Python/FastAPI backend
│   ├── main.py
│   └── requirements.txt
├── frontend/         # Flutter frontend
│   ├── lib/
│   └── pubspec.yaml
└── docs/            # Additional documentation
```

## Questions?

Feel free to open an issue with the `question` label if you need help!

## Recognition

Contributors will be acknowledged in the README.md file.

Thank you for your contributions! 🙏