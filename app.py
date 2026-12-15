from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from pojinc.core import PojincCore

app = FastAPI(title="POJINC AI", version="0.2.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST", "DELETE"],
    allow_headers=["*"],
)
core = PojincCore()

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)

class PlanRequest(BaseModel):
    goal: str = Field(min_length=1, max_length=1000)

@app.get("/health")
def health():
    return {
        "status": "ok",
        "name": "POJINC",
        "version": "0.2.0",
        "nova_endpoint": core.nova.url,
        "nova_model": core.nova.model,
    }

@app.post("/api/chat")
async def chat(request: ChatRequest):
    return await core.reply(request.message)

@app.get("/api/memory")
def get_memory():
    return {"items": core.memory.recent(200)}

@app.delete("/api/memory")
def clear_memory():
    core.memory.clear()
    return {"success": True, "message": "POJINC sohbet hafızası temizlendi."}

@app.post("/api/plan")
def plan(request: PlanRequest):
    return core.plan(request.goal)
