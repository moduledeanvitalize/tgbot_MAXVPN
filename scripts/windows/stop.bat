@echo off
echo Stopping VPN Telegram Bot...
echo.

REM Останавливаем процессы Python, связанные с ботом
taskkill /F /IM python.exe /FI "WINDOWTITLE eq *bot.py*" 2>nul

if errorlevel 1 (
    REM Если не нашли по заголовку, пробуем остановить все Python процессы
    echo No bot processes found by window title.
    echo Checking for Python processes...
    
    tasklist | find /I "python.exe" >nul
    if errorlevel 1 (
        echo No Python processes found.
    ) else (
        echo Found Python processes. Stop all? (Y/N)
        set /p confirm=
        if /I "!confirm!" == "Y" (
            taskkill /F /IM python.exe 2>nul
            echo All Python processes stopped!
        ) else (
            echo Cancelled.
        )
    )
) else (
    echo Bot stopped!
)

echo.
pause
