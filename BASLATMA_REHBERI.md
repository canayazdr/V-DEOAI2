# VİDEOAI2 - Hızlı Başlatma Rehberi 🚀

## 1. ADIM: .env Dosyasını Oluştur

Backend klasöründe `.env` dosyası oluşturun ve aşağıdaki içeriği yapıştırın:

**Dosya Yolu:** `backend\.env`

```env
# MongoDB Configuration
MONGO_URL=mongodb://localhost:27017/
DB_NAME=cinecursor

# API Keys
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
EMERGENT_LLM_KEY=your_emergent_key_here

# CORS Settings
CORS_ORIGINS=http://localhost:3000,http://localhost:3001

# Server Configuration
HOST=0.0.0.0
PORT=8000
```

⚠️ **ÖNEMLİ:** API anahtarlarınızı yukarıdaki `your_..._key_here` kısımlarına yazın!

---

## 2. ADIM: MongoDB'yi Başlat

MongoDB'nin çalıştığından emin olun:

```bash
# MongoDB servisini başlat (Windows)
net start MongoDB

# VEYA Docker ile:
docker run -d -p 27017:27017 --name mongodb mongo:latest
```

---

## 3. ADIM: Backend'i Başlat

Terminal 1'de:

```bash
cd backend
pip install -r requirements.txt
uvicorn server:app --reload --host 0.0.0.0 --port 8000
```

✅ Backend çalışıyor! → http://localhost:8000/api

---

## 4. ADIM: Frontend'i Başlat

Terminal 2'de:

```bash
cd frontend
yarn install
# VEYA
npm install

# Başlat
yarn start
# VEYA
npm start
```

✅ Frontend çalışıyor! → http://localhost:3000

---

## 🎬 HAZIR!

Artık VİDEOAI2 tam olarak çalışıyor! 

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000/api
- **API Docs:** http://localhost:8000/docs

---

## 🔥 Hızlı Başlatma Scriptleri

### Windows PowerShell Script (start_all.ps1)

```powershell
# Terminal 1 - Backend
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd backend; uvicorn server:app --reload"

# Terminal 2 - Frontend  
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd frontend; yarn start"
```

### Bash Script (start_all.sh)

```bash
#!/bin/bash

# Terminal 1 - Backend
gnome-terminal -- bash -c "cd backend && uvicorn server:app --reload; exec bash"

# Terminal 2 - Frontend
gnome-terminal -- bash -c "cd frontend && yarn start; exec bash"
```

---

## 🐛 Sorun Giderme

### MongoDB Bağlantı Hatası
```bash
# MongoDB'nin çalıştığını kontrol et
mongosh --eval "db.adminCommand('ping')"
```

### Port Zaten Kullanımda
```bash
# 8000 portunu kullanan process'i bul ve kapat
netstat -ano | findstr :8000
taskkill /PID <PID_NUMBER> /F
```

### Python Modül Hatası
```bash
cd backend
pip install --upgrade -r requirements.txt
```

### React Build Hatası
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

---

## 📚 Dokümantasyon

- API Endpoints: http://localhost:8000/docs
- Film Üretimi: `/api/film/generate`
- Scene Yönetimi: `/api/scenes`
- Karakter Yönetimi: `/api/characters`

---

**Hazırlayan:** AI Cursor Agent 🤖
**Tarih:** 22 Ocak 2026


