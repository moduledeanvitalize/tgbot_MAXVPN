@echo off
REM VPN Telegram Bot - Install Dependencies Script for Windows

echo Installing dependencies...
echo.

REM Переход в корневую директорию проекта
cd /d "%~dp0..\.."

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH!
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

REM Check if requirements.txt exists
if not exist requirements.txt (
    echo requirements.txt not found!
    echo Current directory: %cd%
    pause
    exit /b 1
)

REM Check if .env exists
if not exist .env (
    echo .env file not found!
    echo Please copy .env.example to .env and fill it:
    echo copy .env.example .env
    echo.
    echo Note: This is not critical for installation, continuing...
    echo.
)

REM Install dependencies
echo Installing Python packages...
python -m pip install --upgrade pip
pip install -r requirements.txt

echo.
echo ==================================
echo Dependencies installed successfully!
echo ==================================
echo.
echo Next steps:
echo 1. Copy .env.example to .env (if not done)
echo 2. Edit .env with your settings
echo 3. Run start.bat to launch the bot
echo.
pause
