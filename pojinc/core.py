from pojinc.memory import MemoryStore
from pojinc.nova_client import NovaClient
from pojinc.providers import ProviderGateway

class PojincCore:
    def __init__(self):
        self.memory=MemoryStore(); self.nova=NovaClient(); self.providers=ProviderGateway()

    def messages(self,message:str)->list[dict]:
        rows=[{"role":"system","content":"Sen POJINC'sin. Türkçe ve açık cevap ver. Yapmadığın işlemleri yapılmış gibi söyleme."}]
        for item in self.memory.recent(10):
            if item.get("role") in ("user","assistant") and isinstance(item.get("content"),str):
                rows.append({"role":item["role"],"content":item["content"][:3000]})
        rows.append({"role":"user","content":message})
        return rows

    async def reply(self,message:str,provider:str="nova",options:dict|None=None)->dict:
        message=message.strip()
        provider=provider.lower().strip()
        if provider=="nova":
            answer=await self.nova.ask(message,self.memory.recent())
            result={"provider":"nova.1","ok":bool(answer),"reply":answer,"error":None if answer else "NOVA.1 bağlantısı kurulamadı."}
        else: result=await self.providers.ask(provider,self.messages(message),options)
        answer=result.get("reply")
        if answer:
            self.memory.add("user",message);self.memory.add("assistant",answer)
        return {"name":"POJINC","reply":answer or result.get("error","Yanıt alınamadı."),
                "provider":result.get("provider",provider),"model_connected":bool(result.get("ok")),
                "memory_items":len(self.memory.recent(200)),"error":result.get("error")}

    async def compare(self,message:str,selected:list[str])->dict:
        msgs=self.messages(message.strip());results=[]
        for raw_name in selected[:5]:
            name=raw_name.lower().strip()
            if name=="nova":
                answer=await self.nova.ask(message,self.memory.recent())
                results.append({"provider":"nova.1","ok":bool(answer),"reply":answer,"error":None if answer else "NOVA.1 bağlantısı yok"})
            else: results.append(await self.providers.ask(name,msgs))
        good=[x for x in results if x.get("ok") and x.get("reply")]
        if good:
            self.memory.add("user",message)
            self.memory.add("assistant","\n".join(f'[{x["provider"]}] {x["reply"]}' for x in good))
        return {"results":results,"successful":len(good),"requested":len(results)}

    def plan(self,goal:str)->dict:
        return {"goal":goal.strip(),"status":"awaiting_user_approval",
                "steps":["İsteği netleştir.","Gerekli işlemleri listele.","Kullanıcıdan açık onay al.","Onaylanan güvenli adımları uygula ve doğrula."],
                "executed":False,"message":"Bu yalnızca bir plandır; hiçbir cihaz işlemi yapılmadı."}
