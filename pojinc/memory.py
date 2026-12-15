import json
from pathlib import Path
from threading import Lock

ROOT = Path(__file__).resolve().parent.parent
MEMORY_FILE = ROOT / "data" / "memory.json"

class MemoryStore:
    def __init__(self):
        self._lock = Lock()
        MEMORY_FILE.parent.mkdir(parents=True, exist_ok=True)
        if not MEMORY_FILE.exists():
            MEMORY_FILE.write_text("[]", encoding="utf-8")

    def _load(self) -> list[dict]:
        try:
            rows = json.loads(MEMORY_FILE.read_text(encoding="utf-8"))
            return rows if isinstance(rows, list) else []
        except (OSError, json.JSONDecodeError):
            return []

    def add(self, role: str, content: str) -> None:
        with self._lock:
            rows = self._load()
            rows.append({"role": role, "content": content[:4000]})
            temp = MEMORY_FILE.with_suffix(".tmp")
            temp.write_text(json.dumps(rows[-200:], ensure_ascii=False, indent=2), encoding="utf-8")
            temp.replace(MEMORY_FILE)

    def recent(self, limit: int = 12) -> list[dict]:
        with self._lock:
            return self._load()[-max(0, min(limit, 200)):]

    def clear(self) -> None:
        with self._lock:
            MEMORY_FILE.write_text("[]", encoding="utf-8")
