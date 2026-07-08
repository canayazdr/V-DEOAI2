# VİDEOAI2

**AI destekli video üretim platformu**

Tek prompttan tam film üretimi, sahne yönetimi, karakter tutarlılığı ve Hollywood kalitesinde post-prodüksiyon.

Detaylı Türkçe dokümantasyon: [README_TR.md](README_TR.md)

---

## Özellikler

- **AI Director** — Tek prompttan tam film üretimi, 5 paralel AI worker
- **Scene Management** — Sora 2 entegrasyonu, multi-track timeline
- **Character Consistency** — DNA tabanlı karakter sistemi
- **Hollywood Polish** — 4K upscaling, color grading, film grain
- **Smart QA** — GPT-4V + Claude ile otomatik kalite kontrolü

---

## Tech Stack

| Katman | Teknoloji |
|--------|-----------|
| Backend | FastAPI, Python, MongoDB |
| Frontend | React, Radix UI, Tailwind |
| AI | OpenAI, Anthropic, Replicate, Sora 2 |
| Video | FFmpeg, upscaling pipeline |

---

## Hızlı Başlangıç

```bash
# 1. API anahtarlarını backend/.env dosyasına ekle
# 2. MongoDB başlat (Docker önerilen)
docker run -d -p 27017:27017 --name mongodb mongo:latest

# 3. START.bat ile başlat veya:
cd backend && pip install -r requirements.txt && uvicorn server:app --reload
cd frontend && yarn install && yarn start
```

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/api
- API Docs: http://localhost:8000/docs

---

## Proje Yapısı

```
VİDEOAI2/
├── backend/          FastAPI API + AI pipeline
├── frontend/         React web arayüzü
├── tests/            Test dosyaları
├── START.bat         Tek tıkla başlatma
└── README_TR.md      Detaylı Türkçe kılavuz
```

---

## Kurulum Kılavuzları

- [BASLATMA_KILAVUZU_V2.md](BASLATMA_KILAVUZU_V2.md)
- [MONGODB_KURULUM.md](MONGODB_KURULUM.md)
- [VIDEO_PROVIDERS_SETUP.md](VIDEO_PROVIDERS_SETUP.md)
