import os
import httpx

class NovaClient:
    """Connects to the user's local llama.cpp OpenAI-compatible server."""

    def __init__(self):
        self.url = os.getenv(
            "NOVA1_CHAT_URL",
            "http://127.0.0.1:8081/v1/chat/completions",
        ).strip()
        self.model = os.getenv("NOVA1_MODEL", "qwen2.5-1.5b")

    async def ask(self, message: str, history: list[dict]) -> str | None:
        if not self.url:
            return None
        messages = [{
            "role": "system",
            "content": (
                "Sen POJINC'sin. Türkçe, açık ve yardımcı cevap ver. "
                "Gerçekleştirmediğin işlemleri yapılmış gibi söyleme. "
                "Cihazda işlem yapman istenirse önce izin gerektiğini belirt."
            ),
        }]
        for item in history[-10:]:
            role = item.get("role")
            content = item.get("content")
            if role in ("user", "assistant") and isinstance(content, str):
                messages.append({"role": role, "content": content[:3000]})
        messages.append({"role": "user", "content": message})
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": 0.7,
            "max_tokens": 256,
            "stream": False,
        }
        try:
            async with httpx.AsyncClient(timeout=90) as client:
                response = await client.post(self.url, json=payload)
                response.raise_for_status()
                data = response.json()
            choices = data.get("choices", [])
            if choices:
                answer = choices[0].get("message", {}).get("content")
                if isinstance(answer, str) and answer.strip():
                    return answer.strip()[:8000]
            # Also accept simple custom NOVA.1 response formats.
            answer = data.get("reply") or data.get("response") or data.get("text")
            return answer.strip()[:8000] if isinstance(answer, str) and answer.strip() else None
        except (httpx.HTTPError, ValueError, KeyError, TypeError, IndexError):
            return None
