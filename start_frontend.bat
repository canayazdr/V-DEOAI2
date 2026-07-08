@echo off
chcp 65001 >nul
echo ====================================
echo   VIDEOAI2 FRONTEND STARTING...
echo ====================================
echo.

cd /d "%~dp0frontend"
npm start

pause
