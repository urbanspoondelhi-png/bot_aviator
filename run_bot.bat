@echo off
echo 🚀 Starting Ace Aviator Bot...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed or not in PATH
    echo.
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo ✅ Python found!
echo.

REM Install Flask if not already installed
echo 📦 Installing required packages...
python -m pip install flask >nul 2>&1

echo.
echo 🎯 Choose how to run the bot:
echo.
echo 1. Command Line Interface (CLI)
echo 2. Web Interface (Browser)
echo.
set /p choice="Enter your choice (1 or 2): "

if "%choice%"=="1" (
    echo.
    echo 🖥️ Starting CLI version...
    python aviator_bot.py
) else if "%choice%"=="2" (
    echo.
    echo 🌐 Starting web interface...
    echo Open your browser and go to: http://localhost:5000
    echo.
    python web_interface.py
) else (
    echo ❌ Invalid choice. Please run the script again.
    pause
)

pause
