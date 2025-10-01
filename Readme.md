# LOCAL-RAG-JJ

## 🤖 RAG Chatbot Application

AI-powered document Q&A system using Retrieval-Augmented Generation (RAG). Upload PDF documents and chat with intelligent responses based on document content.

## 🏗️ Architecture

- **Backend**: FastAPI + Python 3.10
- **AI**: Multiple LLM options (OpenAI, Google Gemini, Anthropic Claude, Ollama)
- **Vector DB**: ChromaDB
- **Frontend**: HTML/CSS/JS + WebSocket
- **Deployment**: Docker

## 📁 Project Structure

```
LOCAL-RAG-JJ/
├── app/
│   ├── main.py              # Single app with all LLM options
│   └── utils.py             # RAG utility functions & LangChain chains
├── db/                      # ChromaDB vector database storage
├── documents/               # Uploaded PDF files storage
├── static/                  # CSS and assets
├── templates/               # HTML templates
├── Dockerfile               # Container configuration
└── requirements.txt         # All LLM dependencies
```

## 🚀 Quick Start

```bash
git clone https://github.com/juanjovip2490/LOCAL-RAG-JJ.git
cd LOCAL-RAG-JJ
pip install -r requirements.txt
cd app
python -m uvicorn main:app --reload
```

## 🔧 LLM Configuration

Edit `app/main.py` line 18 to change LLM provider:

```python
# Change this line to use different AI models:
LLM_PROVIDER = "ollama"  # Options: "openai", "gemini", "claude", "ollama", "demo"
```

### API Keys Setup (if needed):

Create `app/.env` file:

```bash
# For OpenAI
OPENAI_API_KEY=your_openai_key

# For Google Gemini  
GOOGLE_API_KEY=your_google_key

# For Anthropic Claude
ANTHROPIC_API_KEY=your_anthropic_key
OPENAI_API_KEY=your_openai_key  # Claude uses OpenAI embeddings

# For Ollama (Free) - No API key needed!
# Just install: https://ollama.ai/download
# Then run: ollama pull llama3.2
```

## 🔧 Features

- ✅ PDF document upload and processing
- ✅ Real-time WebSocket chat interface
- ✅ History-aware RAG implementation
- ✅ Vector database storage with ChromaDB
- ✅ Multiple LLM options: OpenAI GPT, Google Gemini, Anthropic Claude, Ollama (free), Demo
- ✅ Docker containerization
- ✅ No API key required with Ollama option

## 🐳 Docker Deployment

```bash
docker build -t local-rag-jj .
docker run -d -p 8000:8000 --name rag-chatbot local-rag-jj
```

## 📚 Usage

1. Open http://localhost:8000
2. Upload a PDF document
3. Navigate to chat interface
4. Ask questions about your document

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

## 📄 License

MIT License