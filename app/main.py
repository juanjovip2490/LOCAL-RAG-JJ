from fastapi import FastAPI, File, UploadFile, Request, WebSocket, status, BackgroundTasks
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from langchain_chroma import Chroma
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain.chains import create_retrieval_chain
from utils import load_split_pdf_file, build_history_aware_retriever, build_qa_chain
from dotenv import load_dotenv
import os

load_dotenv()
docs_dir = '../documents'
db_dir = '../db'

templates = Jinja2Templates(directory = "../templates")
app = FastAPI()
app.mount("/static", StaticFiles(directory = "../static"), name = "static")

# ========== LLM CONFIGURATION ==========
# Change LLM_PROVIDER to use different AI models:
# Options: "openai", "gemini", "claude", "ollama", "demo"
LLM_PROVIDER = "ollama"  # Default: Free Ollama

def get_llm_and_embedding():
    if LLM_PROVIDER == "openai":
        from langchain_openai import ChatOpenAI, OpenAIEmbeddings
        llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.6)
        embedding = OpenAIEmbeddings(model="text-embedding-3-small")
        
    elif LLM_PROVIDER == "gemini":
        from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
        llm = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.6)
        embedding = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
        
    elif LLM_PROVIDER == "claude":
        from langchain_anthropic import ChatAnthropic
        from langchain_openai import OpenAIEmbeddings  # Claude uses OpenAI embeddings
        llm = ChatAnthropic(model="claude-3-sonnet-20240229", temperature=0.6)
        embedding = OpenAIEmbeddings(model="text-embedding-3-small")
        
    elif LLM_PROVIDER == "ollama":
        from langchain_ollama import OllamaLLM
        from langchain_community.embeddings import OllamaEmbeddings
        llm = OllamaLLM(model="llama3.2")
        embedding = OllamaEmbeddings(model="llama3.2")
        
    else:  # demo
        llm = None
        embedding = None
        
    return llm, embedding

llm, embedding = get_llm_and_embedding()

@app.get("/", response_class = HTMLResponse)
def return_homepage(request: Request):
    return templates.TemplateResponse(request = request, name = "index.html")

def create_db_from_file(uploaded_file):
    if LLM_PROVIDER != "demo":
        docs = load_split_pdf_file(f'{docs_dir}/{uploaded_file.filename}')
        db = Chroma.from_documents(persist_directory = db_dir,
                                   documents = docs, 
                                   embedding = embedding)
    
@app.post("/")
def upload_pdf_file(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    if file.filename.endswith('.pdf'):
        contents = file.file.read()
        with open(f'{docs_dir}/{file.filename}', 'wb') as f:
            f.write(contents)
        file.file.close()
    background_tasks.add_task(create_db_from_file, file)
    return RedirectResponse(url = "/chatting", status_code = status.HTTP_303_SEE_OTHER)

@app.get("/chatting", response_class = HTMLResponse)
def return_homepage(request: Request):
    return templates.TemplateResponse(request = request, name = "chatting.html")

@app.websocket("/chatting")
async def websocket_chat(websocket: WebSocket):
    await websocket.accept()
    
    # Demo responses for when no LLM is configured
    demo_responses = [
        f"Demo mode active (LLM_PROVIDER={LLM_PROVIDER}). Your question: ",
        "This is a mock response. Configure a real LLM to get AI answers. Question: ",
        "Demo response based on your document. You asked: "
    ]
    response_index = 0
    
    while True:
        user_input = await websocket.receive_text()
        
        if LLM_PROVIDER == "demo" or llm is None:
            # Demo mode
            response = demo_responses[response_index % len(demo_responses)] + user_input
            response_index += 1
        else:
            # Real LLM processing
            db = Chroma(persist_directory = db_dir, embedding_function = embedding)
            retriever = db.as_retriever()

            history_aware_retriever = build_history_aware_retriever(llm, retriever)
            qa_chain = build_qa_chain(llm)
            history_rag_chain = create_retrieval_chain(history_aware_retriever, qa_chain)

            store = {}
            def get_session_history(session_id: str) -> BaseChatMessageHistory:
                if session_id not in store:
                    store[session_id] = ChatMessageHistory()
                return store[session_id]

            conversational_rag_chain = RunnableWithMessageHistory(
                history_rag_chain,
                get_session_history,
                input_messages_key="input",
                history_messages_key="chat_history",
                output_messages_key="answer",
            )

            response = conversational_rag_chain.invoke(
                {"input": user_input},
                config={"configurable": {"session_id": "default"}},  
            )["answer"]
            
        await websocket.send_text(response)