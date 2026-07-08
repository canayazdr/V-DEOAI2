# 🎬 VİDEOAI2 - AI-Powered Video Production Platform

## 🚀 HIZLI BAŞLATMA (3 Adım!)

### 1️⃣ API Anahtarlarını Ekle

`backend\.env` dosyasını açın ve API anahtarlarınızı ekleyin:

```env
OPENAI_API_KEY=sk-...  # OpenAI API key
ANTHROPIC_API_KEY=sk-ant-...  # Anthropic Claude API key
```

### 2️⃣ MongoDB'yi Başlat

**Seçenek A - Docker (Önerilen):**
```bash
docker run -d -p 27017:27017 --name mongodb mongo:latest
```

**Seçenek B - Windows Service:**
```bash
net start MongoDB
```

### 3️⃣ Projeyi Başlat

**KOLAY YOL:** `START.bat` dosyasına çift tıklayın!

**VEYA Manuel:**
```bash
# Terminal 1 - Backend
cd backend
pip install -r requirements.txt
uvicorn server:app --reload

# Terminal 2 - Frontend
cd frontend
yarn install
yarn start
```

## ✅ Kurulum Tamamlandı!

- 🎨 **Frontend:** http://localhost:3000
- 🔧 **Backend API:** http://localhost:8000/api
- 📚 **API Docs:** http://localhost:8000/docs

---

## 🎯 Özellikler

### 🤖 AI Director (Film Üretimi)
- Tek prompttan tam film üretimi
- 5 paralel AI worker
- Otomatik sahne planlama
- Karakter tutarlılığı

### 🎬 Scene Management
- Sora 2 entegrasyonu
- Multi-track timeline
- Drag & drop düzenleme
- Real-time önizleme

### 👤 Character Consistency
- DNA-based karakter sistemi
- Hex-code renk paletleri
- Otomatik tutarlılık kontrolü

### 🎨 Hollywood Polish Pipeline
- 4K upscaling
- Profesyonel color grading
- Film grain efektleri
- HDR mastering

### 🔍 Smart QA System
- Multi-AI validasyon (GPT-4V + Claude)
- Otomatik kalite kontrolü
- Tutarlılık skorlama

---

## 📁 Proje Yapısı

```
VİDEOAI2/
├── backend/                 # FastAPI Backend
│   ├── server.py           # Ana sunucu
│   ├── services/           # AI servisleri
│   │   ├── ai_worker_pool.py
│   │   ├── character_dna.py
│   │   ├── hollywood_polish.py
│   │   └── smart_qa.py
│   ├── videos/             # Üretilen videolar
│   ├── exports/            # Export edilen filmler
│   └── .env                # Çevre değişkenleri
│
├── frontend/               # React Frontend
│   ├── src/
│   │   ├── pages/
│   │   │   ├── FilmGeneratorPage.jsx
│   │   │   ├── EditorPage.jsx
│   │   │   └── ProjectsPage.jsx
│   │   └── components/
│   │       ├── ProductionDashboard.jsx
│   │       ├── AIDirectorPanel.jsx
│   │       └── ...
│   └── package.json
│
├── START.bat              # 🚀 Otomatik başlatıcı
├── start_videoai2.ps1     # PowerShell script
└── BASLATMA_REHBERI.md    # Detaylı rehber
```

---

## 🔧 Teknolojiler

### Backend
- **FastAPI** - Modern Python web framework
- **MongoDB** - NoSQL veritabanı
- **Anthropic Claude** - AI planlama
- **OpenAI Sora 2** - Video üretimi
- **FFmpeg** - Video işleme

### Frontend
- **React 19** - UI framework
- **Radix UI** - Component library
- **TailwindCSS** - Styling
- **Recharts** - Grafikler
- **Axios** - HTTP client

---

## 📊 API Endpoints

### Film Generation
```
POST /api/film/generate
GET  /api/film/{film_id}/status
GET  /api/film/{film_id}
DELETE /api/film/{film_id}
```

### Scene Management
```
POST /api/scenes
GET  /api/scenes/{scene_id}
PUT  /api/scenes/{scene_id}
POST /api/scenes/{scene_id}/generate
```

### Character Management
```
POST /api/characters
GET  /api/characters/{character_id}
PUT  /api/characters/{character_id}
```

---

## 🐛 Sorun Giderme

### MongoDB Bağlantı Hatası
```bash
# Docker kontrol
docker ps | grep mongodb

# Service kontrol (Windows)
sc query MongoDB
```

### Port Kullanımda
```bash
# Port'u kullanan process'i bul
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Python Modül Hatası
```bash
cd backend
pip install --upgrade pip
pip install -r requirements.txt
```

### React Build Hatası
```bash
cd frontend
rm -rf node_modules
yarn install
# VEYA
npm install
```

---

## 📝 Gereksinimler

- **Python** 3.10+
- **Node.js** 18+
- **MongoDB** 6.0+
- **FFmpeg** 6.0+
- **API Keys:**
  - OpenAI (Sora 2 için)
  - Anthropic (Claude için)

---

## 🎓 Kullanım Örnekleri

### Film Üretimi
```javascript
// 5 dakikalık film üret
POST /api/film/generate
{
  "story": "Bir astronotun Mars'ta yaşadığı macera...",
  "config": {
    "duration": 5,
    "quality": "cinema",
    "aspectRatio": "16:9",
    "characterConsistency": true,
    "versionsPerScene": 3,
    "workers": 5
  }
}
```

### Scene Generation
```javascript
// Tek sahne üret
POST /api/scenes/{scene_id}/generate
{
  "prompt": "A futuristic city at sunset, cinematic",
  "duration": 12,
  "size": "1792x1024",
  "model": "sora-2"
}
```

---

## 🏆 Özellikler & Yetenekler

✅ **AI Director** - Tam otomasyon
✅ **Multi-GPU Support** - Paralel üretim
✅ **Character DNA** - %100 tutarlılık
✅ **Smart QA** - Otomatik kalite kontrolü
✅ **Hollywood Polish** - Profesyonel post-production
✅ **Real-time Preview** - Canlı önizleme
✅ **Export Options** - MP4, MOV, WebM
✅ **4K Upscaling** - Ultra HD çıktı

---

## 💡 Pro İpuçları

1. **Karakter Tutarlılığı** için `versionsPerScene: 3` kullanın
2. **Hızlı Üretim** için `quality: "mobile"` seçin
3. **Sinema Kalitesi** için `quality: "cinema"` + `upscale: true`
4. **Paralel İşleme** için `workers: 5` ayarlayın
5. **MongoDB** yoksa Docker ile hızlıca başlatın

---

## 🤝 Destek

Sorun mu yaşıyorsunuz? 

1. `BASLATMA_REHBERI.md` dosyasını okuyun
2. API Docs'u kontrol edin: http://localhost:8000/docs
3. Loglara bakın: `backend/server.py` terminalinde

---

## 📄 Lisans

Bu proje özel kullanım içindir.

---

## 🎬 Film Üretim Süreci

```
1. PRE-PRODUCTION (0-20%)
   ├── Film planı oluştur (Claude)
   ├── Karakter DNA'ları oluştur
   └── Sahne breakdown

2. PRODUCTION (20-80%)
   ├── 5 paralel worker ile sahne üretimi
   ├── Sora 2 video generation
   └── Character consistency check

3. VALIDATION (80-90%)
   ├── Multi-AI quality check
   ├── Consistency scoring
   └── Auto-fix minor issues

4. ASSEMBLY (90-100%)
   ├── Scene stitching
   ├── Hollywood polish
   ├── 4K upscaling (opsiyonel)
   └── Final export

5. COMPLETE! 🎉
```

---

**Hazırlayan:** AI Cursor Agent 🤖  
**Tarih:** 22 Ocak 2026  
**Versiyon:** 2.0.0

**🚀 İyi eğlenceler!**


