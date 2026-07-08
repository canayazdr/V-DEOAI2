"""
VİDEOAI2 - .env Dosyası Oluşturucu
Bu script backend/.env dosyasını otomatik oluşturur.
"""
import os
from pathlib import Path

# Script'in bulunduğu dizin
script_dir = Path(__file__).parent
backend_dir = script_dir / "backend"
env_file = backend_dir / ".env"

# .env içeriği
env_content = """# MongoDB Configuration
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
"""

try:
    # .env dosyasını oluştur
    with open(env_file, 'w', encoding='utf-8') as f:
        f.write(env_content)
    
    print(f"✅ .env dosyası başarıyla oluşturuldu: {env_file}")
    print("\n⚠️  ÖNEMLİ: API anahtarlarınızı düzenlemeyi unutmayın!")
    print("   - OPENAI_API_KEY: OpenAI API anahtarınız")
    print("   - ANTHROPIC_API_KEY: Anthropic Claude API anahtarınız")
    print("   - EMERGENT_LLM_KEY: Emergent veya alternatif LLM API anahtarınız")
    
except Exception as e:
    print(f"❌ Hata: {e}")


