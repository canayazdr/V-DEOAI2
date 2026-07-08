@echo off
chcp 65001 >nul
echo ====================================
echo   VIDEOAI2 BACKEND STARTING...
echo ====================================
echo.

cd /d "%~dp0backend"
python server.py

pause
