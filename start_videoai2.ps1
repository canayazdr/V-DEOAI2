# VIDEOAI2 - Baslat Script
# PowerShell ile calistirin: .\start_videoai2.ps1

Write-Host "VIDEOAI2 Baslatiliyor..." -ForegroundColor Cyan
Write-Host ""

# Proje dizini
$PROJECT_DIR = $PSScriptRoot

# .env dosyasini kontrol et
$ENV_FILE = Join-Path $PROJECT_DIR "backend\.env"
if (-not (Test-Path $ENV_FILE)) {
    Write-Host "UYARI: .env dosyasi bulunamadi!" -ForegroundColor Yellow
    Write-Host ".env dosyasi olusturuluyor..." -ForegroundColor Yellow
    
    $ENV_CONTENT = "# MongoDB Configuration`nMONGO_URL=mongodb://localhost:27017/`nDB_NAME=cinecursor`n`n# API Keys`nOPENAI_API_KEY=your_openai_api_key_here`nANTHROPIC_API_KEY=your_anthropic_api_key_here`nEMERGENT_LLM_KEY=your_emergent_key_here`n`n# CORS Settings`nCORS_ORIGINS=http://localhost:3000,http://localhost:3001`n`n# Server Configuration`nHOST=0.0.0.0`nPORT=8000"
    
    Set-Content -Path $ENV_FILE -Value $ENV_CONTENT -Encoding UTF8
    Write-Host ".env dosyasi olusturuldu!" -ForegroundColor Green
    Write-Host "UYARI: API anahtarlarini .env dosyasina eklemeyi unutmayin!" -ForegroundColor Yellow
    Write-Host ""
    Pause
}

# MongoDB kontrolu
Write-Host "MongoDB kontrol ediliyor..." -ForegroundColor Cyan
$mongoProcess = Get-Process -Name "mongod" -ErrorAction SilentlyContinue
if (-not $mongoProcess) {
    Write-Host "MongoDB calismiyor!" -ForegroundColor Yellow
    Write-Host "MongoDB baslat: net start MongoDB" -ForegroundColor Yellow
    Write-Host "VEYA Docker: docker run -d -p 27017:27017 --name mongodb mongo" -ForegroundColor Yellow
    Write-Host ""
    
    $response = Read-Host "MongoDB'siz devam edilsin mi? (E/H)"
    if ($response -ne "E" -and $response -ne "e") {
        Write-Host "Iptal edildi" -ForegroundColor Red
        exit
    }
}
else {
    Write-Host "MongoDB calisiyor!" -ForegroundColor Green
}

Write-Host ""
Write-Host "Backend baslatiliyor..." -ForegroundColor Cyan

# Backend terminali
$backendPath = Join-Path $PROJECT_DIR "backend"
$backendCommand = "cd '$backendPath'; pip install -q -r requirements.txt; uvicorn server:app --reload --host 0.0.0.0 --port 8000"

Start-Process powershell -ArgumentList "-NoExit", "-Command", $backendCommand

Start-Sleep -Seconds 3

Write-Host "Frontend baslatiliyor..." -ForegroundColor Cyan

# Frontend terminali
$frontendPath = Join-Path $PROJECT_DIR "frontend"

# Yarn veya npm kontrolu
$useYarn = Test-Path (Join-Path $frontendPath "yarn.lock")
if ($useYarn) {
    $frontendCommand = "cd '$frontendPath'; yarn install; yarn start"
} else {
    $frontendCommand = "cd '$frontendPath'; npm install; npm start"
}

Start-Process powershell -ArgumentList "-NoExit", "-Command", $frontendCommand

Write-Host ""
Write-Host "VIDEOAI2 baslatildi!" -ForegroundColor Green
Write-Host ""
Write-Host "Adresler:" -ForegroundColor Cyan
Write-Host "   Frontend: http://localhost:3000" -ForegroundColor White
Write-Host "   Backend API: http://localhost:8000/api" -ForegroundColor White
Write-Host "   API Docs: http://localhost:8000/docs" -ForegroundColor White
Write-Host ""

