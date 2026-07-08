"""
Professional .env Setup Script
Creates backend/.env with all necessary API keys
"""
import os
from pathlib import Path

ROOT_DIR = Path(__file__).parent
ENV_FILE = ROOT_DIR / "backend" / ".env"

env_template = """# MongoDB Configuration
MONGO_URL=mongodb://localhost:27017/
DB_NAME=cinecursor

# AI API Keys
ANTHROPIC_API_KEY=your_anthropic_api_key_here
OPENAI_API_KEY=your_openai_api_key_here

# ===== VIDEO GENERATION PROVIDERS =====
# At least ONE of these is required for video generation

# RUNWAY ML (RECOMMENDED - Highest Quality)
# Get your key from: https://app.runwayml.com/ → Settings → API Keys
# $10 free credits, then ~$0.05-0.10 per video
RUNWAY_API_KEY=your_runway_api_key_here

# LUMA AI (Alternative - Fast & Good Quality)
# Get your key from: https://lumalabs.ai/dream-machine → Settings → API
# 30+ free videos per month
LUMA_API_KEY=your_luma_api_key_here

# OPTIONAL (not needed yet)
EMERGENT_LLM_KEY=your_emergent_key_here

# CORS Settings
CORS_ORIGINS=http://localhost:3000,http://localhost:3001

# Server Configuration
HOST=0.0.0.0
PORT=8000
"""

print("=" * 60)
print("🎬 VİDEOAI2 - Professional Video Generation Setup")
print("=" * 60)
print()

# Check if .env already exists
if ENV_FILE.exists():
    print(f"⚠️  .env dosyası zaten var: {ENV_FILE}")
    response = input("Üzerine yazmak istiyor musun? (E/H): ")
    if response.upper() != 'E':
        print("❌ İşlem iptal edildi")
        exit(0)

# Create .env file
try:
    with open(ENV_FILE, "w", encoding="utf-8") as f:
        f.write(env_template.strip())
    
    print(f"✅ .env dosyası oluşturuldu: {ENV_FILE}")
    print()
    print("=" * 60)
    print("📋 SONRA YAPILACAKLAR:")
    print("=" * 60)
    print()
    print("1️⃣  .env dosyasını aç ve API key'lerini ekle:")
    print(f"    {ENV_FILE}")
    print()
    print("2️⃣  EN AZ BİR video provider API key'i gerekli:")
    print("    • RUNWAY_API_KEY (ÖNERİLEN)")
    print("      → https://app.runwayml.com/")
    print("    • LUMA_API_KEY (Alternatif)")
    print("      → https://lumalabs.ai/dream-machine")
    print()
    print("3️⃣  Anthropic API key (Film planı için gerekli):")
    print("    • ANTHROPIC_API_KEY")
    print("      → https://console.anthropic.com/settings/keys")
    print()
    print("4️⃣  Backend'i başlat:")
    print("    cd backend")
    print("    python -m uvicorn server:app --reload")
    print()
    print("5️⃣  Frontend'i başlat:")
    print("    cd frontend")
    print("    npm install --legacy-peer-deps")
    print("    npm start")
    print()
    print("=" * 60)
    print("📖 Detaylı bilgi için:")
    print("   VIDEO_PROVIDERS_SETUP.md")
    print("=" * 60)
    
except Exception as e:
    print(f"❌ Hata: {e}")
    exit(1)


