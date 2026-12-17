"""Small, bounded text/document ingestion helpers."""
import base64
import binascii

MAX_BYTES = 5 * 1024 * 1024
ALLOWED_TEXT = {"text/plain", "text/markdown", "text/csv", "application/json"}
ALLOWED_IMAGES = {"image/jpeg", "image/png", "image/webp"}

def decode_upload(name: str, mime_type: str, encoded: str):
    if not isinstance(encoded, str) or len(encoded) > (MAX_BYTES * 4 // 3 + 16):
        raise ValueError("Dosya 5 MB sınırını aşıyor.")
    try: raw = base64.b64decode(encoded, validate=True)
    except (binascii.Error, ValueError): raise ValueError("Base64 dosya verisi geçersiz.")
    if not raw or len(raw) > MAX_BYTES: raise ValueError("Dosya boş veya 5 MB sınırını aşıyor.")
    mime = (mime_type or "").lower().split(";")[0].strip()
    if mime in ALLOWED_TEXT:
        try: text = raw.decode("utf-8")
        except UnicodeDecodeError: raise ValueError("Metin dosyası UTF-8 olmalı.")
        return {"name": name[:120], "kind": "text", "mime_type": mime,
                "text": text[:100000], "bytes": len(raw)}
    if mime == "application/pdf":
        try:
            from pypdf import PdfReader
            import io
            reader = PdfReader(io.BytesIO(raw))
            text = "\n".join((page.extract_text() or "") for page in reader.pages[:40])
            return {"name": name[:120], "kind": "text", "mime_type": mime,
                    "text": text[:100000], "pages": len(reader.pages), "bytes": len(raw)}
        except ImportError:
            raise ValueError("PDF okuma için pypdf bağımlılığı kurulu değil.")
        except Exception:
            raise ValueError("PDF okunamadı veya desteklenmiyor.")
    if mime in ALLOWED_IMAGES:
        return {"name": name[:120], "kind": "image", "mime_type": mime,
                "data": encoded, "bytes": len(raw)}
    raise ValueError("Desteklenen türler: TXT, MD, CSV, JSON, PDF, JPG, PNG, WEBP.")
