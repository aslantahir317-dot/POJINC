"""Honest POJINC feature registry: distinguishes implemented features from roadmap items."""

FEATURES = [
    {"id":"text_chat","name":"Metin sohbeti","status":"implemented","detail":"NOVA.1 ve yapılandırılmış sağlayıcı adaptörleri üzerinden metin sohbeti."},
    {"id":"conversation_memory","name":"Sohbet hafızası","status":"implemented","detail":"Son konuşma kayıtlarını yerel hafıza deposunda tutma."},
    {"id":"provider_compare","name":"AI karşılaştırma","status":"implemented","detail":"Seçilen sağlayıcılardan yanıt alıp sonuçları karşılaştırma."},
    {"id":"task_plans","name":"Görev planlama","status":"implemented","detail":"Görev adımlarını oluşturma; plan tek başına cihaz işlemi yapmaz."},
    {"id":"image_input","name":"Görsel anlama","status":"planned","detail":"Görsel yükleme ve modele güvenli aktarım henüz eklenmedi."},
    {"id":"document_input","name":"Belge okuma","status":"planned","detail":"PDF ve belge ayrıştırma henüz eklenmedi."},
    {"id":"audio_video","name":"Ses ve video","status":"planned","detail":"Ses/video alma ve üretme henüz eklenmedi."},
    {"id":"reasoning_controls","name":"Akıl yürütme seviyesi","status":"planned","detail":"Model destekliyorsa basit/dengeli/derin seçimi henüz eklenmedi."},
    {"id":"tool_calls","name":"AI araç çağrıları","status":"planned","detail":"İzinli araçlar, onay akışı ve işlem kaydı henüz eklenmedi."},
    {"id":"structured_output","name":"Yapılandırılmış JSON çıktısı","status":"planned","detail":"Şema doğrulamalı JSON modu henüz eklenmedi."},
    {"id":"model_capability_cards","name":"Model yetenek kartları","status":"planned","detail":"Model başına doğrulanmış bağlam, giriş/çıkış ve lisans bilgileri henüz tamamlanmadı."},
]

def feature_catalog() -> dict:
    return {
        "project": "POJINC",
        "version": "0.4.0",
        "features": FEATURES,
        "implemented": sum(x["status"] == "implemented" for x in FEATURES),
        "planned": sum(x["status"] == "planned" for x in FEATURES),
    }
