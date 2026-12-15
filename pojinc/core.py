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
        connected = answer is not None
        if answer is None:
            answer = (
                "NOVA.1 sunucusuna bağlanamadım. Telefonunda Qwen sunucusunun "
                "127.0.0.1:8081 adresinde çalıştığını kontrol et."
            )
        self.memory.add("user", message)
        self.memory.add("assistant", answer)
        return {
            "name": "POJINC",
            "reply": answer,
            "model_connected": connected,
            "memory_items": len(self.memory.recent(200)),
            "actions": [],
        }

    def plan(self, goal: str) -> dict:
        goal = goal.strip()
        steps = [
            "İsteği ve gerekli bilgileri netleştir.",
            "Yapılacak işlemleri ve olası etkilerini listele.",
            "Kullanıcıdan açık onay al.",
            "Onaylanan güvenli adımları uygula ve sonucu doğrula.",
        ]
        return {
            "goal": goal,
            "status": "awaiting_user_approval",
            "steps": steps,
            "executed": False,
            "message": "Bu yalnızca bir plandır; henüz hiçbir cihaz işlemi yapılmadı.",
        }
