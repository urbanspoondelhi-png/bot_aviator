@echo off
echo.
echo ==========================================
echo 🛩️ SIMPLE AVIATOR BOT - HINDI VERSION 🛩️
echo ==========================================
echo Ye bot bilkul clear batayega ki plane 
echo kitne x pe rokna hai!
echo ==========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python install nahi hai!
    echo.
    echo Python install karo: https://www.python.org/downloads/
    echo Installation ke time "Add Python to PATH" check karna!
    echo.
    pause
    exit /b 1
)

echo ✅ Python mil gaya!
echo 🚀 Bot start kar rahe hain...
echo.

python simple_hindi_bot.py

echo.
echo 👋 Bot band ho gaya!
pause
