#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Update .env file with Replicate API key and disable mock mode"""

import os
from pathlib import Path

# Get the backend directory
backend_dir = Path(__file__).parent / "backend"
env_file = backend_dir / ".env"

# Read existing .env content
env_content = {}
if env_file.exists():
    with open(env_file, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                key, value = line.split('=', 1)
                env_content[key.strip()] = value.strip()

# Update values
env_content['USE_MOCK_VIDEO'] = 'false'
env_content['USE_MOCK_FILM_PLAN'] = 'true'  # Keep film plan mock for now
env_content['REPLICATE_API_KEY'] = os.getenv('REPLICATE_API_KEY', 'r8_BURAYA_REPLICATE_KEY_YAPISTIR')

# Ensure other keys exist
defaults = {
    'MONGO_URL': 'mongodb://localhost:27017/',
    'DB_NAME': 'cinecursor',
    'ANTHROPIC_API_KEY': 'sk-ant-api03-YENI_KEY_BURAYA',
    'OPENAI_API_KEY': 'your_openai_api_key_here',
    'RUNWAY_API_KEY': 'key_0c3d9293748163a1950b198d62564f1d1fc1ecedf8d5c39ef95bd69c1fbcad43f6c8b2c1aec3b9888fcb0129892ac42b56aca5c07025d5f644b9b4363df99617',
    'LUMA_API_KEY': 'your_luma_api_key_here',
    'CORS_ORIGINS': 'http://localhost:3000,http://localhost:3001',
    'HOST': '0.0.0.0',
    'PORT': '8000'
}

for key, value in defaults.items():
    if key not in env_content:
        env_content[key] = value

# Write back to .env
with open(env_file, 'w', encoding='utf-8') as f:
    for key, value in env_content.items():
        f.write(f"{key}={value}\n")

print("✅ .env dosyası güncellendi!")
print("=" * 60)
print("GÜNCEL AYARLAR:")
print("=" * 60)
for key, value in env_content.items():
    if 'KEY' in key or 'TOKEN' in key:
        # Mask sensitive values
        masked_value = value[:20] + "..." if len(value) > 20 else value
        print(f"{key} = {masked_value}")
    else:
        print(f"{key} = {value}")
print("=" * 60)
print("\n🚀 Backend'i şimdi yeniden başlat:")
print("   python -m uvicorn server:app --reload --host 0.0.0.0 --port 8000")


