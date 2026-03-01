@echo off
REM ================================================
REM VPN Telegram Bot - Upload to Server
REM Загрузка бота на сервер с Windows
REM ================================================

echo.
echo ================================================
echo    VPN Bot - Загрузка на сервер
echo ================================================
echo.

REM ==========================================
REM НАСТРОЙТЕ ЭТИ ПАРАМЕТРЫ ПОД ВАШИ ДАННЫЕ
REM ==========================================

REM Адрес сервера
set SERVER_IP=192.168.1.100

REM Пользователь на сервере
set SERVER_USER=root

REM Путь к боту на сервере
set SERVER_PATH=~/vpn-bot

REM Путь к Git Bash (обычно по умолчанию)
set GIT_BASH=C:\Program Files\Git\bin\bash.exe

REM ==========================================
REM НЕ ИЗМЕНЯЙТЕ КОД НИЖЕ
REM ==========================================

REM Проверка наличия Git Bash
if not exist "%GIT_BASH%" (
    echo [ОШИБКА] Git Bash не найден!
    echo Установите Git: https://git-scm.com/download/win
    echo.
    pause
    exit /b 1
)

echo [1/3] Проверка соединения с сервером...
echo.

REM Проверка доступности сервера
ping -n 1 %SERVER_IP% >nul 2>&1
if errorlevel 1 (
    echo [ПРЕДУПРЕЖДЕНИЕ] Сервер %SERVER_IP% недоступен
    echo Продолжить загрузку? (Нажмите Ctrl+C для отмены)
    pause
)

echo [Успешно] Сервер доступен
echo.

echo [2/3] Загрузка файлов на сервер...
echo Сервер: %SERVER_USER%@%SERVER_IP%:%SERVER_PATH%
echo.

REM Переход в корневую директорию проекта
cd /d "%~dp0..\.."

REM Запуск rsync через Git Bash
"%GIT_BASH%" -c "rsync -avz --progress --exclude '__pycache__' --exclude '*.pyc' --exclude 'venv' --exclude '.git' --exclude 'bot.db' --exclude '.env' . %SERVER_USER%@%SERVER_IP%:%SERVER_PATH%/"

if errorlevel 1 (
    echo.
    echo [ОШИБКА] Не удалось загрузить файлы!
    echo.
    echo Возможные причины:
    echo - Неверный логин/пароль
    echo - Сервер недоступен
    echo - Неверный путь на сервере
    echo.
    pause
    exit /b 1
)

echo.
echo [Успешно] Файлы загружены!
echo.

echo [3/3] Следующие шаги:
echo.
echo 1. Подключитесь к серверу:
echo    ssh %SERVER_USER%@%SERVER_IP%
echo.
echo 2. Перезапустите бота:
echo    cd %SERVER_PATH% ^&^& ./update.sh
echo.
echo 3. Или вручную:
echo    cd %SERVER_PATH%
echo    sudo systemctl restart vpn-bot
echo.
echo 4. Проверьте статус:
echo    sudo systemctl status vpn-bot
echo.
echo 5. Просмотрите логи:
echo    sudo journalctl -u vpn-bot -f
echo.

echo ================================================
echo Загрузка завершена успешно!
echo ================================================
echo.

REM Предложить подключиться к серверу
set /p CONNECT="Подключиться к серверу сейчас? (y/n): "
if /i "%CONNECT%"=="y" (
    "%GIT_BASH%" -c "ssh %SERVER_USER%@%SERVER_IP%"
)

pause
