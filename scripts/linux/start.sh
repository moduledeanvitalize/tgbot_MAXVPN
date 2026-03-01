#!/bin/bash

# VPN Telegram Bot - Start Script for Linux

echo "Starting VPN Telegram Bot..."

# Переход в корневую директорию проекта
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/../.."

# Проверка наличия Python
if ! command -v python3 &> /dev/null; then
    echo "Python3 не найден. Установите Python3."
    exit 1
fi

# Проверка наличия .env файла
if [ ! -f .env ]; then
    echo "Файл .env не найден!"
    echo "Скопируйте .env.example в .env и заполните его:"
    echo "cp .env.example .env"
    exit 1
fi

# Проверка и установка зависимостей
if [ ! -d "venv" ]; then
    echo "Создание виртуального окружения..."
    python3 -m venv venv
fi

echo "Активация виртуального окружения..."
source venv/bin/activate

echo "Установка зависимостей..."
pip install -r requirements.txt

echo "Запуск бота..."
python src/bot.py
