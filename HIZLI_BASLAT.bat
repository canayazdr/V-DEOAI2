@echo off
chcp 65001 >nul
title VIDEOAI2 Hizli Baslatici

echo.
echo ========================================
echo     VIDEOAI2 HIZLI BASLATICI
echo ========================================
echo.

cd /d "%~dp0"

echo [1/5] Backend dependencies...
cd backend
pip install -q uvicorn
pip install -q -r requirements.txt
echo Backend dependencies OK!

echo.
echo [2/5] .env dosyasi kontrol...
if not exist .env (
    echo .env olusturuluyor...
    (
        echo # MongoDB Configuration
        echo MONGO_URL=mongodb://localhost:27017/
        echo DB_NAME=cinecursor
        echo.
        echo # API Keys
        echo OPENAI_API_KEY=your_openai_api_key_here
        echo ANTHROPIC_API_KEY=your_anthropic_api_key_here
        echo EMERGENT_LLM_KEY=your_emergent_key_here
        echo.
        echo # CORS Settings
        echo CORS_ORIGINS=http://localhost:3000,http://localhost:3001
        echo.
        echo # Server Configuration
        echo HOST=0.0.0.0
        echo PORT=8000
    ) > .env
    echo .env olusturuldu! API keylerini eklemeyi unutmayin!
)

echo.
echo [3/5] Backend baslatiliyor...
start "VIDEOAI2 Backend" cmd /k "cd /d %~dp0backend && uvicorn server:app --reload --host 0.0.0.0 --port 8000"

timeout /t 3 /nobreak >nul

echo.
echo [4/5] Frontend dependencies...
cd ..\frontend
call npm install --legacy-peer-deps --loglevel=error
echo Frontend dependencies OK!

echo.
echo [5/5] Frontend baslatiliyor...
start "VIDEOAI2 Frontend" cmd /k "cd /d %~dp0frontend && npm start"

echo.
echo ========================================
echo BASARILI! VIDEOAI2 basladi!
echo ========================================
echo.
echo Frontend: http://localhost:3000
echo Backend API: http://localhost:8000/api
echo API Docs: http://localhost:8000/docs
echo.
echo UYARI: API keylerini backend\.env dosyasina eklemeyi unutmayin!
echo.
pause

