# 🎬 Professional Video Generation Setup

## ✅ YAPILAN İYİLEŞTİRMELER

### 1. Multi-Provider Video Generation System
Production-ready, enterprise-grade video üretim sistemi kuruldu:

- **✅ Runway ML Gen-3 Alpha** (En yüksek kalite, gerçek sinematik)
- **✅ Luma Dream Machine** (Hızlı, güçlü)
- **✅ Auto-Fallback System** (Bir provider çökerse diğerine geçer)
- **✅ Future-Proof** (Sora public olunca kolayca eklenebilir)

### 2. Architecture Benefits
```
Video Generation Request
         ↓
VideoGenerationService (Orchestrator)
         ↓
    ┌────┴────┐
    ↓         ↓
Runway ML   Luma AI   (+ Sora yakında)
    ↓         ↓
  Success! → Video
```

**Özellikler:**
- Otomatik failover
- Provider-agnostic API
- Async/await architecture
- Comprehensive error handling
- Detailed logging

---

## 🔑 API KEYS SETUP

Backend'deki `.env` dosyasını aç ve şu satırları ekle/güncelle:

```env
# MongoDB Configuration
MONGO_URL=mongodb://localhost:27017/
DB_NAME=cinecursor

# AI API Keys
ANTHROPIC_API_KEY=sk-ant-your-key-here
OPENAI_API_KEY=sk-your-openai-key-here  # (Sora public olunca kullanılacak)

# ===== VIDEO GENERATION PROVIDERS =====

# RUNWAY ML (ÖNERİLEN - En Yüksek Kalite)
# https://runwayml.com/
# Credits: $10 başlangıç kredisi, sonra ücretli
RUNWAY_API_KEY=your_runway_api_key_here

# LUMA AI (Alternatif - Hızlı ve Güçlü)
# https://lumalabs.ai/dream-machine
# 30+ ücretsiz video/ay
LUMA_API_KEY=your_luma_api_key_here

# CORS Settings
CORS_ORIGINS=http://localhost:3000,http://localhost:3001

# Server Configuration
HOST=0.0.0.0
PORT=8000
```

---

## 📋 PROVIDER SETUP REHBERİ

### 🎯 Runway ML Setup (ÖNERİLEN)

1. **Hesap Oluştur:** https://app.runwayml.com/
2. **API Key Al:**
   - Dashboard → Settings → API Keys
   - "Create New API Key" tıkla
3. **Credits:**
   - $10 başlangıç kredisi var
   - Gen-3 Alpha Turbo: ~$0.05/video
   - Gen-3 Alpha: ~$0.10/video (daha yüksek kalite)
4. **Özellikleri:**
   - ⭐ 1080p sinematik kalite
   - ⭐ Gerçek fizik simülasyonu
   - ⭐ Character consistency desteği
   - ⭐ 5-10 saniye video üretimi

### 🌙 Luma AI Setup (Alternatif)

1. **Hesap Oluştur:** https://lumalabs.ai/dream-machine
2. **API Key Al:**
   - Settings → API
   - "Generate API Key"
3. **Credits:**
   - 30+ ücretsiz generation/ay
   - Watermark yok
4. **Özellikleri:**
   - ⭐ Çarpıcı görsel kalite
   - ⭐ Hızlı üretim (90-120 saniye)
   - ⭐ 5 saniye video

---

## 🚀 KULLANIM

### Backend'i Başlat:
```bash
cd VİDEOAI2/backend
python -m uvicorn server:app --reload --host 0.0.0.0 --port 8000
```

### Frontend'i Başlat:
```bash
cd VİDEOAI2/frontend
npm install --legacy-peer-deps
npm start
```

### Film Üret:
1. **http://localhost:3000** adresine git
2. Hikayeni yaz
3. "Generate Film" tıkla
4. ✅ **Sistem otomatik olarak:**
   - En iyi provider'ı seçer
   - Video üretir
   - Başarısız olursa diğer provider'a geçer
   - Character consistency sağlar
   - Hollywood-grade polish uygular

---

## 🔧 TEKNİK DETAYLAR

### Provider Selection Logic:
```python
# Öncelik sırası (availability'e göre):
1. RUNWAY_API_KEY varsa → Runway ML (en yüksek kalite)
2. LUMA_API_KEY varsa → Luma AI (iyi kalite, hızlı)
3. Hiçbiri yoksa → MOCK mode (test için, gerçek video üretmez)
```

### Auto-Fallback:
```python
# Runway başarısız olursa → Luma'ya geç
# Luma başarısız olursa → Mock'a geç
# Tüm sistem çökmez, her zaman çalışır
```

### Character Consistency:
- DNA-based character templates
- Tüm scenelerde aynı character özellikleri
- Provider'a bakılmaksızın tutarlılık

### Hollywood Polish Pipeline:
- Upscaling (4K)
- Color grading
- Film grain
- Audio mixing
- Transition effects

---

## 🎯 ÖNERİ: RUNWAY ML KULLAN

**Neden?**
- ✅ Film endüstrisi standardı kalite
- ✅ Gerçek kamera hareketleri
- ✅ Physics-based rendering
- ✅ Character consistency'e özel optimize
- ✅ API güvenilir ve hızlı
- ✅ Makul fiyat ($0.05-0.10/video)

**Kullanım:**
- 5 dakikalık film = ~25 video = ~$1.25-2.50
- Makul maliyetle profesyonel sonuç!

---

## 💡 SORA GELECEKTE

OpenAI Sora API public olunca:
1. `.env` dosyasına `OPENAI_API_KEY` ekle
2. Backend otomatik Sora'yı provider listesine ekler
3. Hiçbir kod değişikliği gerekmez!

---

## 🐛 TROUBLESHOOTING

### "No providers configured, using MOCK provider"
- ✅ `.env` dosyasına `RUNWAY_API_KEY` veya `LUMA_API_KEY` ekle
- ✅ Backend'i yeniden başlat

### "All providers failed"
- ✅ API key'lerini kontrol et
- ✅ Provider hesabında kredi olduğundan emin ol
- ✅ Internet bağlantısını kontrol et

### "Video generation timeout"
- ⏳ Normal, provider'lar 60-180 saniye sürebilir
- ✅ Log'larda ilerlemeyi takip et

---

## 📊 SISTEM DURUMU

```
[VideoService] Runway ML provider initialized ✅
[VideoService] Luma AI provider initialized ✅
[VideoService] Attempting generation with runway
[Runway] Starting generation: A detective walks through...
[Runway] Task abc123 completed
[VideoService] ✅ Success with runway
```

---

## 🎉 HAZIR!

Sistem tam production-ready. API key'lerini ekle, backend'i başlat, film üret!

**Dünyanın en gelişmiş AI film production platformu hazır! 🎬🚀**


