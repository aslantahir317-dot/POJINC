# POJINC

Kişisel AI yöneticisi: yerel NOVA.1/Qwen ve isteğe bağlı bulut AI sağlayıcıları için tek sohbet arayüzü.

## Sürüm 0.3.0
- Yerel NOVA.1 bağlantısı (llama.cpp OpenAI uyumlu API)
- OpenRouter, OpenAI, Gemini, DeepSeek, Groq, Together AI ve Ollama adaptörleri
- Sağlayıcı listesi ve çoklu yanıt karşılaştırma API'si
- Kalıcı sohbet hafızası
- Kullanıcı onayı bekleyen görev planları
- Android WebView proje kaynakları

## Kurulum (Termux / Linux)
```bash
python -m pip install -r requirements.txt
uvicorn app:app --host 127.0.0.1 --port 8000
```

NOVA.1 varsayılan olarak `http://127.0.0.1:8081/v1/chat/completions` adresine bağlanır.

## Sağlayıcı ayarları
`.env.example` dosyasını yerel olarak `.env` adıyla kopyala ve kullanacağın sağlayıcıların API anahtarlarını kendi cihazında ortam değişkeni olarak tanımla. Gerçek anahtarları GitHub'a gönderme. Her bulut sağlayıcı kendi hesabını ve API erişimini gerektirir; ücretsiz kullanım ve kota sağlayıcıya göre değişir.

Desteklenen sağlayıcı kimlikleri: `nova`, `openrouter`, `openai`, `gemini`, `deepseek`, `groq`, `together`, `ollama`.

## API
- `GET /health` — servis ve sağlayıcı durumu
- `GET /api/providers` — sağlayıcı yapılandırmaları
- `POST /api/chat` — `{"message":"Merhaba","provider":"gemini"}`
- `POST /api/compare` — `{"message":"...","providers":["nova","gemini"]}`
- `GET /api/memory` — hafıza
- `DELETE /api/memory` — hafızayı temizle
- `POST /api/plan` — görev planı

## Güvenlik ve sınırlar
- Bu proje başka AI servislerinin özel sistemlerine veya hesaplarına izinsiz erişmez.
- Bağlantı yalnızca resmi API, kullanıcının sağladığı erişim veya kullanıcının kendi yerel sunucusu üzerinden olur.
- API anahtarları kaynak kodda tutulmamalıdır.
- Bu sürüm telefon uygulamalarını otomatik yönetmez; planlama ve karşılaştırma yapar.
- Android klasörü kaynak projedir; APK henüz derlenmiş değildir.


## POJINC OS (PC kernel track)

The `os/` directory contains a separate freestanding x86_64 PC-kernel prototype using the Limine boot protocol. It is independent of the Android app and does not embed NOVA.1. A GitHub Actions workflow builds a development ISO and smoke-tests its serial boot output in QEMU. This is an early kernel milestone, not a daily-use OS: hardware drivers, memory management, filesystem, networking, userspace, installer, and real-hardware validation are still future work. Never install this development image over an existing system.

[POJINC OS build workflow](https://github.com/aslantahir317-dot/POJINC/actions/workflows/pojinc-os.yml) · [Kernel documentation](os/README.md)
