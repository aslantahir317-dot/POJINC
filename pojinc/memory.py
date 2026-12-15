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

    def add(self, role: str, content: str) -> None:
        item = {"role": role, "content": content[:4000]}
        with self._lock:
            try:
                rows = json.loads(MEMORY_FILE.read_text(encoding="utf-8"))
                if not isinstance(rows, list):
                    rows = []
            except (OSError, json.JSONDecodeError):
                rows = []
            rows.append(item)
            MEMORY_FILE.write_text(
                json.dumps(rows[-200:], ensure_ascii=False, indent=2),
                encoding="utf-8",
            )

    def recent(self, limit: int = 12) -> list[dict]:
        with self._lock:
            try:
                rows = json.loads(MEMORY_FILE.read_text(encoding="utf-8"))
                return rows[-limit:] if isinstance(rows, list) else []
            except (OSError, json.JSONDecodeError):
                return []
