"""Multi-provider AI gateway. Credentials are read only from environment variables."""
import os
from typing import Any
import httpx

DEFAULT_MODELS = {
    "openrouter": "openai/gpt-4o-mini", "openai": "gpt-4o-mini",
    "gemini": "gemini-2.0-flash", "deepseek": "deepseek-chat",
    "groq": "llama-3.3-70b-versatile",
    "together": "meta-llama/Llama-3.3-70B-Instruct-Turbo",
    "ollama": "qwen2.5:1.5b",
}
ENDPOINTS = {
    "openrouter": "https://openrouter.ai/api/v1/chat/completions",
    "openai": "https://api.openai.com/v1/chat/completions",
    "deepseek": "https://api.deepseek.com/chat/completions",
    "groq": "https://api.groq.com/openai/v1/chat/completions",
    "together": "https://api.together.xyz/v1/chat/completions",
    "ollama": "http://127.0.0.1:11434/v1/chat/completions",
}
ENV_KEYS = {"openrouter": "OPENROUTER_API_KEY", "openai": "OPENAI_API_KEY",
            "deepseek": "DEEPSEEK_API_KEY", "groq": "GROQ_API_KEY",
            "together": "TOGETHER_API_KEY"}

class ProviderGateway:
    def available(self) -> list[dict[str, Any]]:
        result = []
        for name, default in DEFAULT_MODELS.items():
            key = ENV_KEYS.get(name)
            configured = bool(os.getenv(key, "").strip()) if key else name == "ollama"
            if name == "gemini":
                configured = bool(os.getenv("GEMINI_API_KEY", "").strip())
            result.append({"id": name, "model": os.getenv(f"{name.upper()}_MODEL", default),
                           "configured": configured, "requires_key": name != "ollama"})
        return result

    def _payload(self, model: str, messages: list[dict], options: dict) -> dict:
        payload = {"model": model, "messages": messages, "temperature": 0.7, "max_tokens": 500}
        effort = options.get("reasoning_effort")
        if effort in ("low", "medium", "high"):
            payload["reasoning_effort"] = effort
        if options.get("output_format") == "json":
            payload["response_format"] = {"type": "json_object"}
        return payload

    async def ask(self, provider: str, messages: list[dict], options: dict | None = None) -> dict:
        provider = provider.lower().strip()
        options = options or {}
        if provider not in DEFAULT_MODELS:
            return {"provider": provider, "ok": False, "error": "Desteklenmeyen sağlayıcı."}
        if provider == "gemini":
            return await self._gemini(messages, options)
        url = os.getenv(f"{provider.upper()}_BASE_URL", ENDPOINTS.get(provider, ""))
        key = os.getenv(ENV_KEYS.get(provider, ""), "").strip() if provider in ENV_KEYS else ""
        if provider == "ollama":
            url = os.getenv("OLLAMA_CHAT_URL", url)
        elif not key:
            return {"provider": provider, "ok": False, "error": f"{ENV_KEYS.get(provider, 'API_KEY')} ayarlanmamış."}
        model = os.getenv(f"{provider.upper()}_MODEL", DEFAULT_MODELS[provider])
        headers = {"Content-Type": "application/json"}
        if key:
            headers["Authorization"] = f"Bearer {key}"
        try:
            async with httpx.AsyncClient(timeout=75) as client:
                response = await client.post(url, headers=headers,
                                             json=self._payload(model, messages, options))
                response.raise_for_status()
                data = response.json()
            answer = data["choices"][0]["message"]["content"]
            if isinstance(answer, list):
                answer = "".join(str(x.get("text", "")) for x in answer if isinstance(x, dict))
            return {"provider": provider, "model": model, "ok": True, "reply": str(answer)}
        except (httpx.HTTPError, ValueError, KeyError, IndexError, TypeError) as exc:
            return {"provider": provider, "model": model, "ok": False, "error": str(exc)[:300]}

    async def _gemini(self, messages: list[dict], options: dict | None = None) -> dict:
        key = os.getenv("GEMINI_API_KEY", "").strip()
        if not key:
            return {"provider": "gemini", "ok": False, "error": "GEMINI_API_KEY ayarlanmamış."}
        model = os.getenv("GEMINI_MODEL", DEFAULT_MODELS["gemini"])
        if any(isinstance(item.get("content"), list) for item in messages):
            return {"provider": "gemini", "model": model, "ok": False, "error": "Bu sürümde Gemini görsel girdisi etkin değil."}
        prompt = "\n".join(f'{m["role"]}: {m["content"]}' for m in messages)
        generation = {}
        if (options or {}).get("output_format") == "json":
            generation["responseMimeType"] = "application/json"
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        try:
            async with httpx.AsyncClient(timeout=75) as client:
                response = await client.post(url, params={"key": key},
                    json={"contents": [{"parts": [{"text": prompt}]}],
                          **({"generationConfig": generation} if generation else {})})
                response.raise_for_status()
                data = response.json()
            answer = data["candidates"][0]["content"]["parts"][0]["text"]
            return {"provider": "gemini", "model": model, "ok": True, "reply": answer}
        except (httpx.HTTPError, ValueError, KeyError, IndexError, TypeError) as exc:
            return {"provider": "gemini", "model": model, "ok": False, "error": str(exc)[:300]}
