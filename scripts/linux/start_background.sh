#!/bin/bash

# VPN Telegram Bot - Background Start Script for Linux using screen

# Переход в корневую директорию проекта
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/../.."

BOT_NAME="vpn_bot"

# Проверка наличия screen
if ! command -v screen &> /dev/null; then
    echo "screen не установлен. Установка..."
    sudo apt-get update && sudo apt-get install -y screen
fi

# Проверка, запущен ли уже бот
if screen -list | grep -q "$BOT_NAME"; then
    echo "Бот уже запущен!"
    echo "Для просмотра: screen -r $BOT_NAME"
    exit 1
fi

echo "Запуск бота в фоновом режиме..."
screen -dmS $BOT_NAME bash -c "source venv/bin/activate && python src/bot.py"

echo "Бот запущен в фоновом режиме!"
echo ""
echo "Полезные команды:"
echo "  Просмотр логов: screen -r $BOT_NAME (выход: Ctrl+A+D)"
echo "  Остановка: screen -X -S $BOT_NAME quit"
echo "  Список сессий: screen -ls"
