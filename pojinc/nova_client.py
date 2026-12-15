import os
import httpx

class NovaClient:
    """Optional connector for a user-owned NOVA.1 HTTP endpoint."""

    def __init__(self):
        self.url = os.getenv("NOVA1_CHAT_URL", "").strip()

    async def ask(self, message: str, history: list[dict]) -> str | None:
        if not self.url:
            return None
        payload = {"message": message, "history": history}
        try:
            async with httpx.AsyncClient(timeout=45) as client:
                response = await client.post(self.url, json=payload)
                response.raise_for_status()
                data = response.json()
            if isinstance(data, dict):
                answer = data.get("reply") or data.get("response") or data.get("text")
                if isinstance(answer, str) and answer.strip():
                    return answer[:8000]
        except (httpx.HTTPError, ValueError):
            return None
        return None
