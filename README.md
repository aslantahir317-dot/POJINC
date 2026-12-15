# POJINC

**POJINC**, kullanıcısının kendi yapay zekâ altyapısıyla birlikte çalışması için geliştirilen kişisel AI projesidir.

## İlk sürüm: 0.1.0

- Türkçe sohbet arayüzü
- FastAPI tabanlı yerel API
- JSON dosyasında temel sohbet hafızası
- İsteğe bağlı NOVA.1 HTTP bağlantı adaptörü
- Sağlık kontrolü: `GET /health`
- Sohbet: `POST /api/chat`

> Bu sürüm başlangıç prototipidir. NOVA.1 bağlantısı, modelin gerçek HTTP API biçimi doğrulandıktan sonra etkinleştirilmelidir. Cihaz ve uygulama işlemleri otomatik yapılmaz; ileride her işlem açık kullanıcı iznine bağlanacaktır.

## Kurulum

Python 3.10 veya üzeri gerekir.

```bash
python -m pip install -r requirements.txt
uvicorn app:app --host 127.0.0.1 --port 8000
```

Tarayıcıdan `index.html` dosyasını aç. API adresi yerel cihazda `http://127.0.0.1:8000`.

## NOVA.1 bağlantısı

NOVA.1 bir HTTP sohbet uç noktası sunduğunda ortam değişkenini tanımla:

```bash
export NOVA1_CHAT_URL="http://127.0.0.1:8081/chat"
```

Bağlantı adaptörü `message` ve `history` alanlarını JSON olarak gönderir. Yanıtta `reply`, `response` veya `text` alanlarından birini bekler. NOVA.1'in gerçek API'si farklıysa adaptör güncellenmelidir.

## Güvenlik

- Gizli anahtarları GitHub'a yükleme.
- Bu prototip komut çalıştırmaz ve telefondaki uygulamaları kontrol etmez.
- İleride eklenecek cihaz işlemleri izin ve kullanıcı onayı gerektirecek.

## Yol haritası

1. NOVA.1 gerçek API bağlantısını doğrulama
2. Kalıcı ve yönetilebilir hafıza
3. Sohbet geçmişi ve ayarlar
4. İzin kontrollü araç sistemi
5. Android APK paketi
