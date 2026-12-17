from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel,Field
from pojinc.core import PojincCore
from pojinc.capabilities import feature_catalog

app=FastAPI(title="POJINC AI",version="0.4.0")
app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_credentials=False,
                   allow_methods=["GET","POST","DELETE"],allow_headers=["*"])
core=PojincCore()
class ChatRequest(BaseModel):
    message:str=Field(min_length=1,max_length=4000)
    provider:str="nova"
class CompareRequest(BaseModel):
    message:str=Field(min_length=1,max_length=4000)
    providers:list[str]=Field(min_length=1,max_length=5)
class PlanRequest(BaseModel):
    goal:str=Field(min_length=1,max_length=1000)

@app.get("/api/features")
def features(): return feature_catalog()

@app.get("/health")
def health():
    return {"status":"ok","name":"POJINC","version":"0.4.0","providers":core.providers.available()}
@app.get("/api/providers")
def providers(): return {"providers":core.providers.available(),"local_nova":True}
@app.post("/api/chat")
async def chat(request:ChatRequest): return await core.reply(request.message,request.provider)
@app.post("/api/compare")
async def compare(request:CompareRequest): return await core.compare(request.message,request.providers)
@app.get("/api/memory")
def get_memory(): return {"items":core.memory.recent(200)}
@app.delete("/api/memory")
def clear_memory():
    core.memory.clear();return {"success":True}
@app.post("/api/plan")
def plan(request:PlanRequest): return core.plan(request.goal)
