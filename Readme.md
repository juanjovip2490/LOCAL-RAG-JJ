# LOCAL-RAG-JJ

## 🤖 RAG Chatbot Application

AI-powered document Q&A system using Retrieval-Augmented Generation (RAG). Upload PDF documents and chat with intelligent responses based on document content.

## 🏗️ Architecture

- **Backend**: FastAPI + Python 3.10
- **AI**: OpenAI GPT-4o-mini + LangChain
- **Vector DB**: ChromaDB
- **Frontend**: HTML/CSS/JS + WebSocket
- **Deployment**: Docker

## 📁 Project Structure

```
LOCAL-RAG-JJ/
├── app/
│   ├── main.py              # FastAPI application & WebSocket endpoints
│   ├── local_llm_main.py    # Demo version without OpenAI
│   └── utils.py             # RAG utility functions & LangChain chains
├── db/                      # ChromaDB vector database storage
├── documents/               # Uploaded PDF files storage
├── static/                  # CSS and assets
├── templates/               # HTML templates
├── Dockerfile               # Container configuration
├── requirements.txt         # Full dependencies
└── requirements_local.txt   # Demo dependencies
```

## 🚀 Quick Start

### With OpenAI API
```bash
git clone https://github.com/juanjovip2490/LOCAL-RAG-JJ.git
cd LOCAL-RAG-JJ
pip install -r requirements.txt
# Create app/.env with OPENAI_API_KEY=your_key
cd app
python -m uvicorn main:app --reload
```

### Demo Version (No API Key Required)
```bash
pip install -r requirements_local.txt
cd app
python -m uvicorn local_llm_main:app --reload --port 8001
```

## 🔧 Features

- ✅ PDF document upload and processing
- ✅ Real-time WebSocket chat interface
- ✅ History-aware RAG implementation
- ✅ Vector database storage with ChromaDB
- ✅ Docker containerization
- ✅ Demo mode without API requirements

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