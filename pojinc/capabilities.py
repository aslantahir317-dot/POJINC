"""Honest POJINC feature registry; statuses reflect implemented server paths."""
FEATURES = [
    {"id":"text_chat","name":"Metin sohbeti","status":"implemented","detail":"NOVA.1 ve bulut sağlayıcı adaptörleri."},
    {"id":"conversation_memory","name":"Sohbet hafızası","status":"implemented","detail":"Yerel JSON tabanlı geçmiş."},
    {"id":"provider_compare","name":"AI karşılaştırma","status":"implemented","detail":"En fazla beş sağlayıcıdan yanıt karşılaştırma."},
    {"id":"task_plans","name":"Görev planlama","status":"implemented","detail":"Onay bekleyen plan oluşturma; otomatik cihaz işlemi yok."},
    {"id":"document_input","name":"Metin ve PDF okuma","status":"implemented","detail":"TXT/MD/CSV/JSON ve PDF metni, 5 MB sınırı."},
    {"id":"image_input","name":"Görsel gönderme","status":"partial","detail":"JPEG/PNG/WEBP aktarımı; model desteği sağlayıcıya bağlıdır. NOVA.1 için doğrulanmadı."},
    {"id":"reasoning_controls","name":"Akıl yürütme seviyesi","status":"partial","detail":"low/medium/high parametresi uyumlu API sağlayıcılarına gönderilir."},
    {"id":"structured_output","name":"JSON çıktı modu","status":"partial","detail":"Uyumlu API sağlayıcılarına JSON response format parametresi gönderilir."},
    {"id":"tool_calls","name":"Onaylı araçlar","status":"partial","detail":"Yalnızca güvenli hesap makinesi aracı; çalıştırmadan önce açık kullanıcı onayı gerekir."},
    {"id":"model_capability_cards","name":"Model yetenek kataloğu","status":"implemented","detail":"Model ve özellik kayıtları; doğrulanmayan özellikler unknown kabul edilir."},
    {"id":"audio_video","name":"Ses ve video","status":"planned","detail":"Henüz ses/video işleme entegrasyonu yok."},
    {"id":"image_generation","name":"Görsel üretimi","status":"planned","detail":"Henüz görsel üretim sağlayıcısı bağlı değil."},
    {"id":"android_native_ai","name":"Android uygulamasında AI bağlantısı","status":"planned","detail":"Android uygulamasında backend bağlantısı henüz yok."},
}

def feature_catalog() -> dict:
    counts = {state: sum(item["status"] == state for item in FEATURES) for state in ("implemented", "partial", "planned")}
    return {"project": "POJINC", "version": "0.5.0", "features": FEATURES, **counts}
