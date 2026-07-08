#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test MongoDB Atlas Connection
"""
import os
import asyncio
from pathlib import Path
from dotenv import load_dotenv

# Load .env
env_path = Path(__file__).parent / ".env"
load_dotenv(env_path)

print("=" * 60)
print("  MONGODB ATLAS CONNECTION TEST")
print("=" * 60)
print()

mongo_url = os.environ.get('MONGO_URL')
db_name = os.environ.get('DB_NAME', 'cinecursor')

print(f"📍 MongoDB URL: {mongo_url[:50]}...")
print(f"📁 Database: {db_name}")
print()

# Test connection
async def test_connection():
    try:
        print("🔌 Connecting to MongoDB Atlas...")
        
        from motor.motor_asyncio import AsyncIOMotorClient
        
        client = AsyncIOMotorClient(mongo_url, serverSelectionTimeoutMS=10000)
        
        # Test ping
        print("📡 Pinging server...")
        await client.admin.command('ping')
        print("✅ Ping successful!")
        
        # Get database
        db = client[db_name]
        
        # List collections
        print(f"\n📚 Collections in '{db_name}':")
        collections = await db.list_collection_names()
        if collections:
            for coll in collections:
                count = await db[coll].count_documents({})
                print(f"  - {coll}: {count} documents")
        else:
            print("  (No collections yet - database is empty)")
        
        print("\n" + "=" * 60)
        print("  ✅ MONGODB ATLAS CONNECTION SUCCESSFUL!")
        print("=" * 60)
        
        return True
        
    except Exception as e:
        print("\n" + "=" * 60)
        print("  ❌ CONNECTION FAILED!")
        print("=" * 60)
        print(f"\nError: {e}")
        print("\n💡 Common issues:")
        print("  - Check if password is correct in .env")
        print("  - Check if IP is whitelisted (0.0.0.0/0 for all)")
        print("  - Try: pip install 'pymongo[srv]'")
        return False

# Run test
try:
    result = asyncio.run(test_connection())
    if result:
        print("\n✅ You can now start the backend!")
        print("   Run: python server.py")
    else:
        print("\n❌ Fix the issues above first")
except Exception as e:
    print(f"\n❌ Test failed: {e}")

print()
input("Press Enter to close...")
