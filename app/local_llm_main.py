from fastapi import FastAPI, File, UploadFile, Request, WebSocket, status, BackgroundTasks
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import json

docs_dir = '../documents'
templates = Jinja2Templates(directory = "../templates")
app = FastAPI()
app.mount("/static", StaticFiles(directory = "../static"), name = "static")

# Mock responses for demo without OpenAI
mock_responses = [
    "Based on the document, this appears to be related to the main topic discussed.",
    "The document contains relevant information about this subject.",
    "According to the uploaded content, here's what I found...",
    "This question relates to the key concepts in your document."
]

@app.get("/", response_class = HTMLResponse)
def return_homepage(request: Request):
    return templates.TemplateResponse(request = request, name = "index.html")

@app.post("/")
def upload_pdf_file(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    if file.filename.endswith('.pdf'):
        contents = file.file.read()
        with open(f'{docs_dir}/{file.filename}', 'wb') as f:
            f.write(contents)
        file.file.close()
    return RedirectResponse(url = "/chatting", status_code = status.HTTP_303_SEE_OTHER)

@app.get("/chatting", response_class = HTMLResponse)
def return_homepage(request: Request):
    return templates.TemplateResponse(request = request, name = "chatting.html")

@app.websocket("/chatting")
async def websocket_chat(websocket: WebSocket):
    await websocket.accept()
    response_index = 0
    while True:
        user_input = await websocket.receive_text()
        # Mock response without OpenAI
        response = f"Mock Response: {mock_responses[response_index % len(mock_responses)]} Your question was: '{user_input}'"
        response_index += 1
        await websocket.send_text(response)