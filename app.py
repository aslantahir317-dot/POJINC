from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel, Field
from pojinc.core import PojincCore
from pojinc.capabilities import feature_catalog
from pojinc.models import model_catalog
from pojinc.documents import decode_upload
from pojinc.tools import create_pending, list_pending, approve, reject
from pojinc import cloudpc

ROOT = Path(__file__).resolve().parent
app = FastAPI(title="POJINC AI", version="0.6.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=False,
                   allow_methods=["GET", "POST", "DELETE"], allow_headers=["*"])
core = PojincCore()

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    provider: str = "openrouter"
    reasoning_effort: str | None = None
    output_format: str = "text"
    image_data_url: str | None = None
class CompareRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    providers: list[str] = Field(min_length=1, max_length=5)
class PlanRequest(BaseModel):
    goal: str = Field(min_length=1, max_length=1000)
class UploadRequest(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    mime_type: str
    data_base64: str
class ToolRequest(BaseModel):
    tool: str
    arguments: dict
class DecisionRequest(BaseModel):
    tool_id: str

class CloudSessionRequest(BaseModel):
    session_id: str | None = None
class CloudFileRequest(BaseModel):
    session_id: str
    path: str = Field(min_length=1, max_length=240)
    content: str = Field(max_length=256000)
class CloudCommandRequest(BaseModel):
    session_id: str
    command: str = Field(min_length=1, max_length=500)

@app.get("/", response_class=HTMLResponse)
@app.get("/index.html", response_class=HTMLResponse)
def home():
    index_file = ROOT / "index.html"
    if not index_file.is_file():
        return HTMLResponse(
            "<!doctype html><html lang='tr'><meta charset='utf-8'>"
            "<meta name='viewport' content='width=device-width,initial-scale=1'>"
            "<title>POJINC</title><body style='font-family:system-ui;background:#0b1020;color:white;padding:24px'>"
            "<h1>POJINC</h1><p>Arayüz dosyası sunucuya eklenmemiş. "
            "Render dağıtımında doğru GitHub dalını seçip yeniden dağıtın.</p></body></html>",
            status_code=503,
        )
    return FileResponse(index_file, media_type="text/html; charset=utf-8")
@app.get("/api/features")
def features():
    return feature_catalog()
@app.get("/api/models")
def models():
    return model_catalog()
@app.get("/health")
def health():
    return {"status":"ok","name":"POJINC","version":"0.6.0","providers":core.providers.available()}
@app.get("/api/providers")
def providers():
    return {"providers":core.providers.available(),"local_models":False}
@app.post("/api/chat")
async def chat(request: ChatRequest):
    if request.reasoning_effort not in (None,"low","medium","high"):
        raise HTTPException(400,"Akıl yürütme seviyesi geçersiz.")
    if request.output_format not in ("text","json"):
        raise HTTPException(400,"Çıktı biçimi text veya json olmalı.")
    if request.image_data_url:
        if len(request.image_data_url)>7_000_000 or not request.image_data_url.startswith(("data:image/jpeg;base64,","data:image/png;base64,","data:image/webp;base64,")):
            raise HTTPException(400,"Görsel JPEG, PNG veya WEBP olmalı ve 5 MB'ı aşmamalı.")
        messages=core.messages(request.message)
        messages[-1]["content"]=[{"type":"text","text":request.message},{"type":"image_url","image_url":{"url":request.image_data_url}}]
        result=await core.providers.ask(request.provider,messages,{"reasoning_effort":request.reasoning_effort,"output_format":request.output_format})
        answer=result.get("reply")
        if answer:
            core.memory.add("user",request.message+" [görsel]")
            core.memory.add("assistant",answer)
        return {"name":"POJINC","reply":answer or result.get("error","Yanıt alınamadı."),"provider":result.get("provider",request.provider),"model_connected":bool(result.get("ok")),"error":result.get("error")}
    return await core.reply(request.message,request.provider,{"reasoning_effort":request.reasoning_effort,"output_format":request.output_format})
@app.post("/api/compare")
async def compare(request: CompareRequest):
    return await core.compare(request.message,request.providers)
@app.get("/api/memory")
def get_memory():
    return {"items":core.memory.recent(200)}
@app.delete("/api/memory")
def clear_memory():
    core.memory.clear()
    return {"success":True}
@app.post("/api/plan")
def plan(request: PlanRequest):
    return core.plan(request.goal)
@app.post("/api/documents/ingest")
def ingest_document(request: UploadRequest):
    try:
        return decode_upload(request.name,request.mime_type,request.data_base64)
    except ValueError as exc:
        raise HTTPException(400,str(exc))

@app.post("/api/computer/session")
def computer_session():
    return cloudpc.create_session()
@app.get("/api/computer/files")
def computer_files(session_id: str):
    try: return cloudpc.list_files(session_id)
    except ValueError as exc: raise HTTPException(400, str(exc))
@app.get("/api/computer/file")
def computer_read_file(session_id: str, path: str):
    try: return cloudpc.read_file(session_id, path)
    except ValueError as exc: raise HTTPException(400, str(exc))
@app.post("/api/computer/file")
def computer_write_file(request: CloudFileRequest):
    try: return cloudpc.write_file(request.session_id, request.path, request.content)
    except ValueError as exc: raise HTTPException(400, str(exc))
@app.post("/api/computer/command")
def computer_command(request: CloudCommandRequest):
    try: return cloudpc.run_command(request.session_id, request.command)
    except ValueError as exc: raise HTTPException(400, str(exc))
@app.get("/api/tools/pending")
def pending_tools():
    return {"items":list_pending()}
@app.post("/api/tools/request")
def request_tool(request: ToolRequest):
    try:
        return create_pending(request.tool,request.arguments)
    except ValueError as exc:
        raise HTTPException(400,str(exc))
@app.post("/api/tools/approve")
def approve_tool(request: DecisionRequest):
    try:
        return approve(request.tool_id)
    except ValueError as exc:
        raise HTTPException(400,str(exc))
@app.post("/api/tools/reject")
def reject_tool(request: DecisionRequest):
    try:
        return reject(request.tool_id)
    except ValueError as exc:
        raise HTTPException(400,str(exc))
