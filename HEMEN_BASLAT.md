# 🚀 VİDEOAI2 - HEMEN BAŞLAT!

## ⚡ 3 Adımda Başlat

### 1️⃣ API Anahtarlarını Ekle (2 dk)

**Dosya:** `backend\.env` (zaten oluşturuldu!)

Aşağıdaki satırları düzenle:
```env
OPENAI_API_KEY=your_openai_api_key_here     ← BURAYA OPENAI KEY
ANTHROPIC_API_KEY=your_anthropic_api_key_here  ← BURAYA ANTHROPIC KEY
```

💡 **API Anahtarı Nereden Alınır?**
- OpenAI: https://platform.openai.com/api-keys
- Anthropic: https://console.anthropic.com/

---

### 2️⃣ MongoDB Başlat (1 dk)

**Seçenek A - Docker (En Kolay!):**
```bash
docker run -d -p 27017:27017 --name mongodb mongo
```

**Seçenek B - Windows Service:**
```bash
net start MongoDB
```

**Seçenek C - MongoDB Yok mu?**
MongoDB'yi şuradan indir: https://www.mongodb.com/try/download/community
VEYA Docker Desktop yükle: https://www.docker.com/products/docker-desktop

---

### 3️⃣ Projeyi Başlat (2 tıklama!)

#### ✨ **KOLAY YOL (ÖNERİLEN):**

`START.bat` dosyasına **ÇİFT TIKLA!** 🖱️

Otomatik olarak:
- ✅ Backend başlatılacak (Port 8000)
- ✅ Frontend başlatılacak (Port 3000)
- ✅ 2 terminal penceresi açılacak

---

#### 🔧 **MANUEL YOL:**

**Terminal 1 - Backend:**
```bash
cd backend
pip install -r requirements.txt
uvicorn server:app --reload
```

**Terminal 2 - Frontend:**
```bash
cd frontend
yarn install
yarn start
```

---

## ✅ BAŞARILI! Projen Hazır

📍 **Adresler:**
- 🎨 Frontend: http://localhost:3000
- 🔧 Backend API: http://localhost:8000/api
- 📚 API Docs: http://localhost:8000/docs

---

## 🎬 İlk Filmini Üret!

1. http://localhost:3000 aç
2. "Film Generator" sayfasına git
3. Hikayeni yaz: *"Bir astronotun Mars'ta keşif macerası..."*
4. Ayarları seç:
   - Duration: 5 minutes
   - Quality: Cinema
   - Workers: 5
5. **"Generate Film"** butonuna tıkla!

Film üretimi başlayacak ve her sahne için ilerleme göreceksin! 🎥

---

## 🐛 Sorun mu Yaşıyorsun?

### "ModuleNotFoundError" Hatası
```bash
cd backend
pip install --upgrade pip
pip install -r requirements.txt
```

### "Port already in use" Hatası
```bash
# 8000 portunu kullanılan process'i bul
netstat -ano | findstr :8000
# Görünen PID'yi kapat
taskkill /PID XXXX /F
```

### MongoDB Bağlanamıyor
```bash
# Docker kontrol
docker ps | grep mongo

# Windows service kontrol
sc query MongoDB
```

### Frontend Build Hatası
```bash
cd frontend
rm -rf node_modules
yarn install
```

---

## 💡 Pro İpuçları

1. **İlk Kurulum:**
   - Backend başlat → 30 saniye bekle → Frontend başlat
   - API'nin hazır olduğunu göreceksin!

2. **Hızlı Test:**
   - http://localhost:8000/api adresine git
   - JSON yanıt görüyorsan BAŞARILI! ✅

3. **API Keyleri Test:**
   - http://localhost:8000/docs → "Try it out"
   - Herhangi bir endpoint'i test et

4. **MongoDB Sorun mu?**
   - Geçici olarak olmadan da çalışır
   - Ancak veriler kaybolur (restart'ta)

---

## 📞 Yardım

Hala sorun mu var?

1. Terminal loglarına bak (hata mesajları orada)
2. `BASLATMA_REHBERI.md` dosyasını oku
3. API Docs'u kontrol et: http://localhost:8000/docs

---

## 🎯 Hızlı Kontrol Listesi

- [ ] `.env` dosyasında API keyleri var
- [ ] MongoDB çalışıyor
- [ ] Backend başladı (http://localhost:8000/api)
- [ ] Frontend başladı (http://localhost:3000)
- [ ] Her iki terminalde de hata yok

Hepsi ✅ ise **HAZIRSIN!** 🚀

---

**Son Güncelleme:** 22 Ocak 2026
**Hazırlayan:** AI Cursor Agent 🤖

🎬 **İyi Filmler!**


