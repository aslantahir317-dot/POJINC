# POJINC

POJINC, NOVA.1 ve Termux'tan bağımsız çalışan, bulut sunucusunda barındırılabilen bir AI uygulamasıdır.

## 0.6.0 — Bağımsız sunucu mimarisi

- NOVA.1 istemcisi ve localhost:8081 bağlantısı kaldırıldı.
- Ollama ve tüm yerel model bağlantıları kaldırıldı.
- Arayüz FastAPI sunucusundan / adresinde sunulur; kullanıcı cihazında localhost veya Termux gerekmez.
- Bulut sağlayıcıları: OpenRouter, OpenAI, Gemini, DeepSeek, Groq ve Together AI.
- API anahtarları yalnızca barındırma sunucusunun ortam değişkenlerinde tutulur.
- Hafıza, görev planı, belge okuma, model kataloğu ve onaylı hesap makinesi korunur.

## Buluta dağıtım

Depoda Render için render.yaml bulunur. GitHub deposunu Render'a bağlayıp Blueprint üzerinden servisi oluştur. Ardından Render servisinin Environment bölümüne kullanacağın sağlayıcının API anahtarını ekle (örneğin OPENROUTER_API_KEY) ve dağıtımın tamamlanmasını bekle. Render adresini açınca POJINC arayüzü aynı sunucudan yüklenir.

Render ücretsiz servisleri boşta kaldığında uykuya geçebilir ve ilk açılışta gecikme yaşanabilir. Bulut AI sağlayıcısı için ilgili sağlayıcının API anahtarı gerekir; uygulama kendiliğinden ücretsiz AI kotası oluşturmaz.

## İsteğe bağlı yerel geliştirici çalıştırması

Termux gerektirmez. Geliştirici isterse bilgisayarında Python ile çalıştırabilir: python -m pip install -r requirements.txt ardından uvicorn app:app --host 127.0.0.1 --port 8000. Bu yalnızca geliştirme seçeneğidir; son kullanıcı Termux kurmaz.

## Sunucu ortam değişkenleri

OPENROUTER_API_KEY, OPENAI_API_KEY, GEMINI_API_KEY, DEEPSEEK_API_KEY, GROQ_API_KEY, TOGETHER_API_KEY. Gerçek anahtarları GitHub'a ekleme; barındırma panelinin Environment bölümünü kullan.

## API uçları

- GET / — POJINC arayüzü
- GET /health — servis durumu
- GET /api/features — özellik durumu
- GET /api/models — bulut model kataloğu
- GET /api/providers — sağlayıcı yapılandırması
- POST /api/chat — sohbet
- POST /api/compare — bulut sağlayıcı karşılaştırması
- GET ve DELETE /api/memory — sohbet hafızası
- POST /api/plan — görev planı
- POST /api/documents/ingest — belge metni çıkarma
- POST /api/tools/request, /api/tools/approve, /api/tools/reject — onaylı hesap makinesi

## Güvenlik ve sınırlar

- POJINC, NOVA.1'e, Ollama'ya, localhost'taki başka bir modele veya Termux'a bağlanmaz.
- API anahtarları istemci arayüzüne gönderilmez; yalnızca backend ortamından okunur.
- Araç katmanı yalnızca sınırlı matematik hesaplamasına izin verir; kabuk komutu veya cihaz kontrolü yapmaz.
- PDF içinden metin çıkarılır; taranmış sayfalarda OCR yapılmaz.
- Ses, video ve görsel üretimi henüz bağlı değildir.
- Görsel girdisi yalnızca görseli destekleyen OpenAI-uyumlu sağlayıcı/model kombinasyonlarında çalışabilir.
- Akıl yürütme ve JSON parametreleri sağlayıcı/model desteğine bağlıdır.
- Bu sürüm yerel Android APK değildir; bağımsız bulut web uygulamasıdır. Android APK istemcisi ayrı geliştirme işidir.
- Üretim ortamında kimlik doğrulama, kullanıcı bazlı yetkilendirme, oran sınırı ve kalıcı veritabanı tabanlı hafıza eklenmelidir.

GitHub Actions, backend sözdizimi kontrolü ve birim testlerini .github/workflows/backend-checks.yml üzerinden çalıştırır.
