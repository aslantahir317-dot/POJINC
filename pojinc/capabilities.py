"""POJINC feature registry; local NOVA.1 and Termux are not dependencies."""
FEATURES=[
 {"id":"text_chat","name":"Bulut AI sohbeti","status":"implemented","detail":"OpenRouter, OpenAI, Gemini, DeepSeek, Groq ve Together API adaptörleri."},
 {"id":"conversation_memory","name":"Sohbet hafızası","status":"implemented","detail":"POJINC sunucusunda JSON tabanlı sohbet geçmişi."},
 {"id":"provider_compare","name":"AI karşılaştırma","status":"implemented","detail":"En fazla beş bulut sağlayıcıdan yanıt karşılaştırma."},
 {"id":"task_plans","name":"Görev planlama","status":"implemented","detail":"Onay bekleyen plan oluşturma; otomatik cihaz işlemi yok."},
 {"id":"document_input","name":"Metin ve PDF okuma","status":"implemented","detail":"TXT/MD/CSV/JSON ve PDF metni, 5 MB sınırı."},
 {"id":"image_input","name":"Görsel gönderme","status":"partial","detail":"JPEG/PNG/WEBP aktarımı; OpenAI uyumlu model desteğine bağlıdır."},
 {"id":"reasoning_controls","name":"Akıl yürütme seviyesi","status":"partial","detail":"low/medium/high parametresi uyumlu API sağlayıcılarına gönderilir."},
 {"id":"structured_output","name":"JSON çıktı modu","status":"partial","detail":"Uyumlu API sağlayıcılarına JSON response format parametresi gönderilir."},
 {"id":"tool_calls","name":"Onaylı araçlar","status":"partial","detail":"Yalnızca güvenli hesap makinesi aracı; çalıştırmadan önce açık kullanıcı onayı gerekir."},\n {"id":"cloud_computer","name":"POJINC Cloud Computer","status":"partial","detail":"Oturum başına izole bulut dosya alanı ve kısıtlı terminal komutları; tam VM veya keyfî kod çalıştırma değildir."},
 {"id":"model_capability_cards","name":"Bulut model kataloğu","status":"implemented","detail":"Bulut sağlayıcı kayıtları; doğrulanmayan özellikler unknown kabul edilir."},
 {"id":"audio_video","name":"Ses ve video","status":"planned","detail":"Henüz ses/video işleme entegrasyonu yok."},
 {"id":"image_generation","name":"Görsel üretimi","status":"planned","detail":"Henüz görsel üretim sağlayıcısı bağlı değil."},
 {"id":"android_native_ai","name":"Android yerel uygulaması","status":"planned","detail":"Bağımsız Android istemcisi henüz geliştirilmedi; POJINC sunucusu Termux gerektirmez."},
]
def feature_catalog():
 counts={state:sum(x["status"]==state for x in FEATURES) for state in ("implemented","partial","planned")}
 return {"project":"POJINC","version":"0.6.0","features":FEATURES,**counts}
