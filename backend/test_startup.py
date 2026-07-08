#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Quick startup test - Find what's failing
"""
import os
import sys
from pathlib import Path

print("=" * 60)
print("  VİDEOAI2 STARTUP TEST")
print("=" * 60)
print()

# Set working directory
backend_dir = Path(__file__).parent
os.chdir(str(backend_dir))
print(f"✅ Working directory: {os.getcwd()}")
print()

# Test 1: .env file
print("🔍 TEST 1: .env file")
env_path = backend_dir / ".env"
if env_path.exists():
    print(f"✅ .env exists at: {env_path}")
    with open(env_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    print(f"✅ .env has {len(lines)} lines")
else:
    print(f"❌ .env NOT FOUND at: {env_path}")
print()

# Test 2: Load .env
print("🔍 TEST 2: Load environment variables")
try:
    from dotenv import load_dotenv
    load_dotenv(env_path)
    print("✅ .env loaded with dotenv")
    
    # Check critical vars
    critical_vars = ['MONGO_URL', 'DB_NAME', 'GROQ_API_KEY', 'REPLICATE_API_KEY']
    for var in critical_vars:
        value = os.environ.get(var)
        if value:
            masked = value[:10] + "..." if len(value) > 10 else value
            print(f"  ✅ {var} = {masked}")
        else:
            print(f"  ❌ {var} = NOT SET")
except Exception as e:
    print(f"❌ ERROR loading .env: {e}")
print()

# Test 3: MongoDB connection
print("🔍 TEST 3: MongoDB connection")
try:
    from motor.motor_asyncio import AsyncIOMotorClient
    import asyncio
    
    mongo_url = os.environ.get('MONGO_URL')
    if not mongo_url:
        print("❌ MONGO_URL not set!")
    else:
        print(f"📍 Connecting to: {mongo_url}")
        
        async def test_mongo():
            client = AsyncIOMotorClient(mongo_url, serverSelectionTimeoutMS=5000)
            # Try to get server info
            await client.admin.command('ping')
            return True
        
        result = asyncio.run(test_mongo())
        print("✅ MongoDB connection successful!")
        
except Exception as e:
    print(f"❌ MongoDB connection FAILED: {e}")
    print("\n💡 SOLUTION:")
    print("   - Make sure MongoDB is running")
    print("   - Check MONGO_URL in .env")
    print("   - Try: mongod --dbpath C:\\data\\db")
print()

# Test 4: Services import
print("🔍 TEST 4: Services import")
try:
    from services.video_providers import get_video_service
    print("✅ video_providers OK")
    
    from services.character_dna import CharacterDNAManager
    print("✅ character_dna OK")
    
    from services.scene_transitions import get_transition_engine
    print("✅ scene_transitions OK")
    
except Exception as e:
    print(f"❌ Services import failed: {e}")
    import traceback
    traceback.print_exc()
print()

# Test 5: Try to actually start server
print("🔍 TEST 5: Start server test")
print("Trying to run server.py...\n")
print("=" * 60)

try:
    # Import and check if it runs
    import server
    print("\n❌ WEIRD: server.py imported but didn't start!")
    print("This means server.py has no __main__ block running")
except SystemExit as e:
    print(f"\n⚠️  Server exited with code: {e.code}")
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    import traceback
    traceback.print_exc()

print()
print("=" * 60)
input("\nPress Enter to close...")
