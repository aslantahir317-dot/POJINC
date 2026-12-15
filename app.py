from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from pojinc.core import PojincCore

app = FastAPI(title="POJINC AI", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
core = PojincCore()

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)

@app.get("/health")
def health():
    return {"status": "ok", "name": "POJINC", "version": "0.1.0"}

@app.post("/api/chat")
async def chat(request: ChatRequest):
    return await core.reply(request.message)
