"""Cloud model catalog. Local models and NOVA.1 are intentionally excluded."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
REGISTRY=ROOT/"data"/"models.json"
DEFAULT_MODELS=[
 {"id":"openrouter","name":"OpenRouter modelleri","provider":"cloud","status":"requires-api-key","input":["text"],"output":["text"],"reasoning_effort":"provider/model dependent","tools":"unknown","structured_output":"provider/model dependent"},
 {"id":"openai","name":"OpenAI","provider":"cloud","status":"requires-api-key","input":["text"],"output":["text"],"reasoning_effort":"model dependent","tools":"unknown","structured_output":"model dependent"},
 {"id":"gemini","name":"Google Gemini","provider":"cloud","status":"requires-api-key","input":["text"],"output":["text"],"reasoning_effort":"model dependent","tools":"unknown","structured_output":"model dependent"},
 {"id":"deepseek","name":"DeepSeek","provider":"cloud","status":"requires-api-key","input":["text"],"output":["text"],"reasoning_effort":"model dependent","tools":"unknown","structured_output":"model dependent"},
 {"id":"groq","name":"Groq","provider":"cloud","status":"requires-api-key","input":["text"],"output":["text"],"reasoning_effort":"model dependent","tools":"unknown","structured_output":"model dependent"},
 {"id":"together","name":"Together AI","provider":"cloud","status":"requires-api-key","input":["text"],"output":["text"],"reasoning_effort":"model dependent","tools":"unknown","structured_output":"model dependent"},
]
def model_catalog():
 rows=list(DEFAULT_MODELS)
 try:
  custom=json.loads(REGISTRY.read_text("utf-8"))
  if isinstance(custom,list): rows.extend(x for x in custom if isinstance(x,dict) and x.get("id") and x.get("provider")=="cloud")
 except (OSError,ValueError): pass
 return {"models":rows,"count":len(rows),"note":"Yalnızca bulut sağlayıcıları listelenir; her sağlayıcı kendi API anahtarını gerektirir."}
