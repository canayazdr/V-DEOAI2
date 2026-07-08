@echo off
chcp 65001 >nul
echo ====================================
echo   INSTALLING GROQ MODULE...
echo ====================================
echo.

cd /d "%~dp0backend"
pip install groq

echo.
echo ====================================
echo   INSTALLATION COMPLETE!
echo ====================================
echo.
echo Now you can run START_BACKEND.bat
echo.

pause
