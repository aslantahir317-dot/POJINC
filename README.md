# POJINC

Kişisel yapay zekâ projesi. POJINC, yerel NOVA/Qwen sunucusuna bağlanır; sohbet hafızası tutar ve kullanıcı onayı bekleyen görev planları oluşturur.

## Sürüm 0.2.0

- Türkçe sohbet arayüzü
- FastAPI API
- JSON tabanlı sohbet hafızası (görüntüleme ve temizleme uç noktaları)
- llama.cpp OpenAI uyumlu sohbet API'si ile NOVA.1 bağlantısı
- Kullanıcı onayı bekleyen görev planlama
- Android WebView uygulama kabuğu kaynakları

## NOVA.1 / Qwen bağlantısı

Önce Termux'ta kendi model sunucunu başlat. Örnek olarak Qwen llama.cpp sunucusu 8081 portunda çalışır:

```bash
llama-server -m models/qwen2.5-1.5b.gguf --host 127.0.0.1 --port 8081 -c 512 -t 2 -np 1
```

POJINC varsayılan olarak şu uç noktaya bağlanır:

`http://127.0.0.1:8081/v1/chat/completions`

Model adını değiştirmek için `NOVA1_MODEL`, uç noktayı değiştirmek için `NOVA1_CHAT_URL` ortam değişkenini kullan. Bu entegrasyon OpenAI uyumlu llama.cpp API'sini bekler; özel NOVA.1 API'si farklıysa adaptörün uyarlanması gerekir.

## Termux API sunucusu

```bash
pip install -r requirements.txt
uvicorn app:app --host 127.0.0.1 --port 8000
```

Sağlık: `GET /health`
Sohbet: `POST /api/chat`
Hafıza: `GET /api/memory`, temizleme: `DELETE /api/memory`
Görev planı: `POST /api/plan` gövdesi: `{"goal":"..."}`

## Android

`android/` klasörü Android Studio/Gradle ile derlenebilecek WebView uygulama kabuğunu içerir. APK henüz derlenmiş değildir. Uygulama, API sunucusu ve yerel model sunucusu çalışırken telefondaki `127.0.0.1` adreslerine bağlanır.

## Güvenlik sınırları

- POJINC bu sürümde komut çalıştırmaz, uygulamaları kontrol etmez veya dosya silmez.
- Görev planları yalnızca öneridir; otomatik yürütme yoktur.
- Gerçek cihaz araçları eklendiğinde her işlem ayrı izin ve kullanıcı onayı gerektirir.
- Gizli anahtarları veya özel verileri GitHub'a yükleme.
