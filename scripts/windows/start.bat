@echo off
echo Starting VPN Telegram Bot...
echo.

REM Переход в корневую директорию проекта
cd /d "%~dp0..\.."

REM Проверка наличия bot.py
if not exist "src\bot.py" (
    echo [ERROR] bot.py not found in src/ folder!
    echo Current directory: %cd%
    pause
    exit /b 1
)

REM Запуск бота
python src\bot.py
pause
