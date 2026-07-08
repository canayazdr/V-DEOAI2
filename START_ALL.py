#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VİDEOAI2 Başlatma Script'i - Encoding sorunlarından kaçınmak için Python ile
"""
import subprocess
import sys
import os
from pathlib import Path
import time

# Renkli output için
def print_banner(text, color=""):
    colors = {
        "green": "\033[92m",
        "red": "\033[91m",
        "yellow": "\033[93m",
        "blue": "\033[94m",
        "reset": "\033[0m"
    }
    c = colors.get(color, "")
    reset = colors.get("reset", "")
    print(f"\n{c}{'='*50}")
    print(f"  {text}")
    print(f"{'='*50}{reset}\n")

def main():
    # Get script directory
    script_dir = Path(__file__).parent.absolute()
    backend_dir = script_dir / "backend"
    
    print_banner("VİDEOAI2 - BACKEND BAŞLATILIYOR", "blue")
    
    # Check if backend exists
    if not backend_dir.exists():
        print_banner("❌ HATA: backend klasörü bulunamadı!", "red")
        print(f"Aranan: {backend_dir}")
        input("Press Enter to exit...")
        return
    
    server_py = backend_dir / "server.py"
    if not server_py.exists():
        print_banner("❌ HATA: server.py bulunamadı!", "red")
        print(f"Aranan: {server_py}")
        input("Press Enter to exit...")
        return
    
    # Change to backend directory
    os.chdir(str(backend_dir))
    print(f"📁 Working directory: {os.getcwd()}")
    
    # Check for groq module
    print("\n🔍 Checking groq module...")
    try:
        import groq
        print("✅ groq module installed")
    except ImportError:
        print_banner("⚠️  groq module not found - Installing...", "yellow")
        subprocess.run([sys.executable, "-m", "pip", "install", "groq"], check=True)
        print_banner("✅ groq module installed successfully!", "green")
    
    # Test import first to catch errors early
    print("🔍 Testing server imports...\n")
    try:
        # Try to import server to catch syntax/import errors
        sys.path.insert(0, str(backend_dir))
        
        print("  - Importing FastAPI...")
        import fastapi
        print("  ✅ FastAPI OK")
        
        print("  - Importing motor (MongoDB)...")
        import motor
        print("  ✅ Motor OK")
        
        print("  - Importing groq...")
        import groq
        print("  ✅ GROQ OK")
        
        print("  - Importing anthropic...")
        import anthropic
        print("  ✅ Anthropic OK")
        
        print("  - Testing server.py imports...")
        # Don't actually import server (it will run), just check syntax
        with open("server.py", "r", encoding="utf-8") as f:
            compile(f.read(), "server.py", "exec")
        print("  ✅ server.py syntax OK")
        
        print("\n✅ All imports successful!\n")
        
    except Exception as e:
        print_banner(f"❌ IMPORT ERROR DETECTED!", "red")
        print(f"\nError: {e}\n")
        import traceback
        traceback.print_exc()
        input("\nPress Enter to close this window...")
        return
    
    # Start server
    print_banner("🚀 Starting FastAPI server...", "green")
    print("📝 Backend log output:\n")
    print("-" * 50)
    print()
    
    try:
        # Run server with full output
        process = subprocess.Popen(
            [sys.executable, "server.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            universal_newlines=True
        )
        
        # Print output in real-time
        for line in process.stdout:
            print(line, end='')
        
        # Wait for process to complete
        process.wait()
        
        # Check exit code
        if process.returncode != 0:
            print_banner(f"\n❌ Server stopped with exit code {process.returncode}", "red")
        else:
            print_banner("\n⏹️  Server stopped normally", "yellow")
            
    except KeyboardInterrupt:
        print_banner("\n⏹️  Server stopped by user (Ctrl+C)", "yellow")
        if process:
            process.terminate()
    except Exception as e:
        print_banner(f"❌ Unexpected error: {e}", "red")
        import traceback
        traceback.print_exc()
    
    input("\nPress Enter to close this window...")

if __name__ == "__main__":
    main()
