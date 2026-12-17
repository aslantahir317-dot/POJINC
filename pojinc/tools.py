"""Safe, approval-gated tools. No shell, filesystem, or arbitrary code execution."""
import ast
import json
import operator
import secrets
from pathlib import Path
from threading import Lock

ROOT = Path(__file__).resolve().parent.parent
PENDING = ROOT / "data" / "pending_tools.json"
_LOCK = Lock()
_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
        ast.Div: operator.truediv, ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod, ast.Pow: operator.pow, ast.USub: operator.neg,
        ast.UAdd: operator.pos}

def _calculate(node, depth=0):
    if depth > 20:
        raise ValueError("İfade çok karmaşık.")
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        if abs(node.value) > 10**12: raise ValueError("Sayı sınırı aşıldı.")
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
        left, right = _calculate(node.left, depth+1), _calculate(node.right, depth+1)
        if isinstance(node.op, ast.Pow) and abs(right) > 8: raise ValueError("Üs sınırı aşıldı.")
        try:
            value = _OPS[type(node.op)](left, right)
        except (ArithmeticError, OverflowError) as exc:
            raise ValueError("Matematik işlemi geçersiz.") from exc
        if abs(value) > 10**15: raise ValueError("Sonuç sınırı aşıldı.")
        return value
    if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
        return _OPS[type(node.op)](_calculate(node.operand, depth+1))
    raise ValueError("Yalnızca temel matematik işlemleri desteklenir.")

def calculate(expression: str):
    if not isinstance(expression, str) or len(expression) > 160:
        raise ValueError("İfade geçersiz veya çok uzun.")
    tree = ast.parse(expression, mode="eval")
    return _calculate(tree.body)

def create_pending(name: str, arguments: dict):
    if name != "calculator" or not isinstance(arguments, dict) or set(arguments) != {"expression"}:
        raise ValueError("Bu araç veya parametreleri izinli değil.")
    calculate(arguments["expression"])
    row = {"id": secrets.token_urlsafe(18), "tool": name,
           "arguments": arguments, "status": "awaiting_approval"}
    with _LOCK:
        PENDING.parent.mkdir(parents=True, exist_ok=True)
        try: rows = json.loads(PENDING.read_text("utf-8"))
        except (OSError, ValueError): rows = []
        rows.append(row)
        PENDING.write_text(json.dumps(rows[-100:], ensure_ascii=False, indent=2), "utf-8")
    return row

def list_pending():
    with _LOCK:
        try: rows = json.loads(PENDING.read_text("utf-8"))
        except (OSError, ValueError): rows = []
    return [x for x in rows if x.get("status") == "awaiting_approval"]

def approve(tool_id: str):
    with _LOCK:
        try: rows = json.loads(PENDING.read_text("utf-8"))
        except (OSError, ValueError): rows = []
        for row in rows:
            if secrets.compare_digest(str(row.get("id", "")), str(tool_id)):
                if row.get("status") != "awaiting_approval":
                    raise ValueError("Bu işlem daha önce sonuçlandırılmış.")
                result = calculate(row["arguments"]["expression"])
                row["status"] = "completed"
                row["result"] = result
                PENDING.write_text(json.dumps(rows[-100:], ensure_ascii=False, indent=2), "utf-8")
                return {"id": tool_id, "status": "completed", "result": result}
    raise ValueError("Onay bekleyen işlem bulunamadı.")

def reject(tool_id: str):
    with _LOCK:
        try: rows = json.loads(PENDING.read_text("utf-8"))
        except (OSError, ValueError): rows = []
        for row in rows:
            if secrets.compare_digest(str(row.get("id", "")), str(tool_id)):
                if row.get("status") != "awaiting_approval":
                    raise ValueError("Bu işlem daha önce sonuçlandırılmış.")
                row["status"] = "rejected"
                PENDING.write_text(json.dumps(rows[-100:], ensure_ascii=False, indent=2), "utf-8")
                return {"id": tool_id, "status": "rejected"}
    raise ValueError("Onay bekleyen işlem bulunamadı.")
