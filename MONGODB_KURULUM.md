# 🗄️ MONGODB PROFESYONELce KURULUM REHBERİ

## ✅ ADIM 1: MongoDB İndir (2 dakika)

1. Bu linke tıkla: https://www.mongodb.com/try/download/community
2. **Version:** 8.0 (Latest stable)
3. **Platform:** Windows
4. **Package:** MSI (önemli!)
5. **İndir** butonuna tıkla

İndirilen dosya: `mongodb-windows-x86_64-8.0.x-signed.msi` (~400 MB)

---

## ✅ ADIM 2: MongoDB Yükle (3 dakika)

1. **İndirdiğin MSI dosyasına çift tıkla**
2. "Next" tıkla
3. "I accept the terms" ✅ işaretle, "Next"
4. **"Complete"** seçeneğini seç (önemli!)
5. "Next" tıkla

### ⚠️ ÖNEMLİ: Service Configuration

6. **"Install MongoDB as a Service"** ✅ işaretli olmalı (varsayılan)
7. **"Run service as Network Service user"** seçili olmalı
8. **"Service Name:"** MongoDB (varsayılan)
9. **"Data Directory:"** `C:\Program Files\MongoDB\Server\8.0\data\` (varsayılan)
10. **"Log Directory:"** `C:\Program Files\MongoDB\Server\8.0\log\` (varsayılan)
11. "Next" tıkla

### Compass (İsteğe Bağlı)

12. **"Install MongoDB Compass"** ✅ (GUI tool, öneriyorum)
13. "Next" tıkla
14. "Install" tıkla
15. Yükleme bitene kadar bekle (2-3 dakika)

---

## ✅ ADIM 3: MongoDB'nin Çalıştığını Doğrula

### YOL 1: Windows Services (Görsel)

1. **Windows tuşu + R** bas
2. `services.msc` yaz, Enter
3. Listede **"MongoDB Server (MongoDB)"** bul
4. Durumu **"Running"** olmalı ✅
5. Başlangıç Türü **"Automatic"** olmalı ✅

### YOL 2: PowerShell (Komut)

```powershell
# Service durumunu kontrol et
Get-Service MongoDB

# Çıktı:
# Status   Name               DisplayName
# ------   ----               -----------
# Running  MongoDB            MongoDB Server (MongoDB)
```

### YOL 3: Bağlantı Testi

```powershell
mongosh
# MongoDB shell'e bağlanacak
# > Connected to MongoDB
```

---

## ✅ ADIM 4: Data Klasörünü Oluştur

MongoDB'nin veri saklaması için:

```powershell
# PowerShell veya CMD (Admin olarak)
mkdir C:\data\db
```

**Not:** MSI installer zaten kendi klasörünü oluşturur, ama bu eski manuel metodlar için backup.

---

## ✅ ADIM 5: VİDEOAI2 .env'i Güncelle

Backend `.env` dosyasında:

```env
# MongoDB - Çalışıyor!
MONGO_URL=mongodb://localhost:27017/
DB_NAME=cinecursor

# Mock modları kapat (gerçek sistem kullan)
USE_MOCK_VIDEO=false
USE_MOCK_FILM_PLAN=false
```

---

## 🔧 SORUN GİDERME

### MongoDB Başlamıyorsa:

```powershell
# Admin PowerShell'de:
net start MongoDB
```

### Port zaten kullanımda (27017):

```powershell
# Hangi program kullanıyor?
netstat -ano | findstr :27017
```

### Manuel Başlatma:

```powershell
# Data path'i belirterek
mongod --dbpath "C:\Program Files\MongoDB\Server\8.0\data"
```

---

## ✅ KURULUM SONRASI TEST

VİDEOAI2 backend'de `test_startup.py` çalıştır:

```bash
cd C:\Users\canay\OneDrive\Masaüstü\VİDEOAI2\backend
python test_startup.py
```

Şunu görmelisin:
```
🔍 TEST 3: MongoDB connection
📍 Connecting to: mongodb://localhost:27017/
✅ MongoDB connection successful!
```

---

## 🎬 SONRAKİ ADIMLAR

1. MongoDB kurulumu tamamlandıktan sonra:
2. `.env` dosyasını güncelle (mock modları kapat)
3. `START_ALL.py` çalıştır
4. Backend başlayacak!

---

**ŞİMDİ SEN:**
1. MongoDB'yi indir (yukarıdaki link)
2. MSI'ı çift tıkla ve adımları takip et
3. "Install MongoDB as a Service" ✅ işaretli olsun
4. Kurulum bitince buraya yaz!

**MongoDB yüklenirken hazırlıyorum, bitince devam edelim!** 🚀
