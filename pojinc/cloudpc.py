"""POJINC Cloud Workspace: isolated file workspaces, not an unrestricted VM or shell."""
from __future__ import annotations
import json
import re
import secrets
import shlex
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "data" / "workspaces"
TOKEN_RE = re.compile(r"^[a-f0-9]{48}$")
MAX_FILE = 256_000
MAX_FILES = 100

def _workspace(token: str) -> Path:
    if not isinstance(token, str) or not TOKEN_RE.fullmatch(token):
        raise ValueError("Çalışma alanı kimliği geçersiz.")
    base = ROOT / token
    base.mkdir(parents=True, exist_ok=True)
    return base

def create_session() -> dict:
    token = secrets.token_hex(24)
    _workspace(token)
    return {"session_id": token, "workspace": "/workspace", "runtime": "isolated-file-workspace"}

def _safe_path(base: Path, name: str) -> Path:
    if not isinstance(name, str) or not name or len(name) > 240:
        raise ValueError("Dosya yolu geçersiz.")
    rel = Path(name)
    if rel.is_absolute() or any(part in ("..", "") for part in rel.parts):
        raise ValueError("Çalışma alanı dışına çıkılamaz.")
    target = (base / rel).resolve()
    if base.resolve() not in target.parents and target != base.resolve():
        raise ValueError("İzin verilmeyen dosya yolu.")
    return target

def list_files(token: str) -> dict:
    base = _workspace(token)
    rows = []
    for p in sorted(base.rglob("*")):
        if len(rows) >= MAX_FILES: break
        if p.is_file():
            rows.append({"path": p.relative_to(base).as_posix(), "size": p.stat().st_size})
    return {"files": rows, "count": len(rows)}

def read_file(token: str, name: str) -> dict:
    base = _workspace(token); p = _safe_path(base, name)
    if not p.is_file(): raise ValueError("Dosya bulunamadı.")
    if p.stat().st_size > MAX_FILE: raise ValueError("Dosya boyutu sınırı aşıldı.")
    try: content = p.read_text("utf-8")
    except UnicodeDecodeError as exc: raise ValueError("Yalnızca UTF-8 metin dosyaları okunabilir.") from exc
    return {"path": name, "content": content}

def write_file(token: str, name: str, content: str) -> dict:
    if not isinstance(content, str) or len(content.encode("utf-8")) > MAX_FILE:
        raise ValueError("Dosya en fazla 256 KB olabilir.")
    base = _workspace(token); p = _safe_path(base, name)
    if p.exists() and not p.is_file(): raise ValueError("Bu yol bir dosya değil.")
    if not p.exists() and sum(1 for x in base.rglob("*") if x.is_file()) >= MAX_FILES:
        raise ValueError("Dosya sayısı sınırı (100) aşıldı.")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return {"saved": True, "path": name, "bytes": len(content.encode("utf-8"))}

def run_command(token: str, command: str) -> dict:
    if not isinstance(command, str) or len(command) > 500:
        raise ValueError("Komut geçersiz veya çok uzun.")
    try: args = shlex.split(command)
    except ValueError as exc: raise ValueError("Komut sözdizimi geçersiz.") from exc
    if not args: return {"output": ""}
    base = _workspace(token)
    cwd = base
    if args[0] == "help":
        out = "Desteklenen komutlar: help, pwd, ls [klasör], mkdir <klasör>, touch <dosya>, cat <dosya>, rm <dosya>\nGüvenlik için shell, ağ erişimi ve keyfî program çalıştırma kapalıdır."
    elif args[0] == "pwd" and len(args) == 1: out = "/workspace"
    elif args[0] == "ls" and len(args) <= 2:
        p = _safe_path(base, args[1]) if len(args) == 2 else base
        if not p.is_dir(): raise ValueError("Klasör bulunamadı.")
        out = "\n".join(("[D] " if x.is_dir() else "[F] ") + x.name for x in sorted(p.iterdir())) or "(boş)"
    elif args[0] == "mkdir" and len(args) == 2:
        _safe_path(base, args[1]).mkdir(parents=True, exist_ok=True); out = "Klasör oluşturuldu."
    elif args[0] == "touch" and len(args) == 2:
        p = _safe_path(base, args[1]); p.parent.mkdir(parents=True, exist_ok=True)
        if not p.exists(): p.write_text("", encoding="utf-8")
        out = "Dosya hazır."
    elif args[0] == "cat" and len(args) == 2: out = read_file(token, args[1])["content"]
    elif args[0] == "rm" and len(args) == 2:
        p = _safe_path(base, args[1])
        if not p.is_file(): raise ValueError("Silinecek dosya bulunamadı.")
        p.unlink(); out = "Dosya silindi."
    else: raise ValueError("Komut desteklenmiyor. 'help' yaz.")
    return {"output": out}
