#!/bin/bash

# VPN Telegram Bot - Stop Script

# Переход в корневую директорию проекта
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/../.."

BOT_NAME="vpn_bot"

if screen -list | grep -q "$BOT_NAME"; then
    echo "Остановка бота..."
    screen -X -S $BOT_NAME quit
    echo "Бот остановлен!"
else
    echo "Бот не запущен"
    
    # Проверка процессов Python
    if pgrep -f "python.*src/bot.py" > /dev/null; then
        echo "Найден процесс src/bot.py. Остановка..."
        pkill -f "python.*src/bot.py"
        echo "Процесс остановлен!"
    fi
fi
