from pojinc.memory import MemoryStore
from pojinc.nova_client import NovaClient

class PojincCore:
    def __init__(self):
        self.memory = MemoryStore()
        self.nova = NovaClient()

    async def reply(self, message: str) -> dict:
        message = message.strip()
        history = self.memory.recent()
        answer = await self.nova.ask(message, history)
        if answer is None:
            answer = (
                "Ben POJINC. Şu an temel çalışma modundayım. "
                "NOVA.1 bağlantısı ayarlandığında mesajları ona iletebilirim."
            )
        self.memory.add("user", message)
        self.memory.add("assistant", answer)
        return {
            "name": "POJINC",
            "reply": answer,
            "model_connected": bool(self.nova.url),
            "memory_items": len(self.memory.recent(200)),
            "actions": [],
            "note": "Cihaz veya uygulama işlemleri bu sürümde otomatik yürütülmez."
        }
