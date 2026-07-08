#!/usr/bin/env python
"""Backend Starter Script"""
import os
import sys
import subprocess

# Backend dizinine git
backend_dir = os.path.join(os.path.dirname(__file__), 'backend')
os.chdir(backend_dir)

print(f"[BACKEND] Working directory: {os.getcwd()}")

# uvicorn'u kur
print("[BACKEND] Installing uvicorn...")
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "uvicorn"], check=False)

# Backend'i başlat
print("[BACKEND] Starting server on http://0.0.0.0:8000")
print("[BACKEND] API Docs: http://localhost:8000/docs")
print("-" * 50)

subprocess.run([
    sys.executable, "-m", "uvicorn", 
    "server:app", 
    "--reload", 
    "--host", "0.0.0.0", 
    "--port", "8000"
])


