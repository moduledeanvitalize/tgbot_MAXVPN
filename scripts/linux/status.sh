#!/bin/bash

# VPN Telegram Bot - Status Check Script

# Переход в корневую директорию проекта
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/../.."

BOT_NAME="vpn_bot"

echo "=== VPN Telegram Bot Status ==="
echo ""

# Проверка screen сессии
if screen -list | grep -q "$BOT_NAME"; then
    echo "✅ Бот запущен в screen сессии '$BOT_NAME'"
    echo ""
    echo "Для просмотра логов: screen -r $BOT_NAME"
    echo "Для выхода из просмотра: Ctrl+A+D"
else
    echo "❌ Screen сессия '$BOT_NAME' не найдена"
fi

echo ""

# Проверка процесса Python
if pgrep -f "python.*src/bot.py" > /dev/null; then
    echo "✅ Процесс src/bot.py запущен"
    echo ""
    ps aux | grep "python.*src/bot.py" | grep -v grep
else
    echo "❌ Процесс src/bot.py не найден"
fi

echo ""
echo "==================================="
