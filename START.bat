@echo off
chcp 65001 >nul
title VİDEOAI2 Başlatıcı

echo.
echo ╔════════════════════════════════════════╗
echo ║     🎬 VİDEOAI2 BAŞLATICI 🎬         ║
echo ╚════════════════════════════════════════╝
echo.

cd /d "%~dp0"

echo 📝 PowerShell scripti çalıştırılıyor...
echo.

powershell -ExecutionPolicy Bypass -File "%~dp0start_videoai2.ps1"

pause


