"""User-editable model capability registry; unknown means not verified."""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "data" / "models.json"

DEFAULT_MODELS = [
    {"id":"nova","name":"NOVA.1 (yerel)","provider":"local","status":"configured-by-user",
     "input":["text"],"output":["text"],"reasoning_effort":False,"tools":False,"structured_output":False,
     "evidence":"runtime configuration; capabilities beyond text are unknown"},
    {"id":"openai","name":"OpenAI compatible","provider":"openai","status":"requires-api-key",
     "input":["text"],"output":["text"],"reasoning_effort":"provider/model dependent","tools":"unknown","structured_output":"provider/model dependent",
     "evidence":"verify exact selected model documentation"},
    {"id":"gemini","name":"Google Gemini","provider":"google","status":"requires-api-key",
     "input":["text"],"output":["text"],"reasoning_effort":"model dependent","tools":"unknown","structured_output":"model dependent",
     "evidence":"verify exact selected model documentation"},
    {"id":"ollama","name":"Ollama local","provider":"local","status":"local-service",
     "input":["text"],"output":["text"],"reasoning_effort":"model dependent","tools":"unknown","structured_output":"model dependent",
     "evidence":"depends on installed model and runtime"},
]

def model_catalog():
    rows = DEFAULT_MODELS
    try:
        custom = json.loads(REGISTRY.read_text("utf-8"))
        if isinstance(custom, list):
            rows = rows + [x for x in custom if isinstance(x, dict) and x.get("id")]
    except (OSError, ValueError):
        pass
    return {"models": rows, "count": len(rows),
            "note": "Bilinmeyen özellikler destekleniyor varsayılmaz; sağlayıcı anahtarı model özelliğini kanıtlamaz."}
