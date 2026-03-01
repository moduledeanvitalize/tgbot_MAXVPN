#!/bin/bash

# VPN Telegram Bot - Quick Server Installation
# Быстрая установка на сервер одной командой

set -e

cat << "EOF"
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║   VPN Telegram Bot - Автоматическая установка на сервер ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
EOF

echo ""
echo "Этот скрипт выполнит:"
echo "  ✓ Обновление системы"
echo "  ✓ Установку необходимых пакетов"
echo "  ✓ Настройку Python окружения"
echo "  ✓ Развертывание бота"
echo "  ✓ Настройку автозапуска"
echo ""
read -p "Продолжить? (y/n) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Установка отменена"
    exit 1
fi

echo ""
echo "1️⃣  Обновление системы..."
sudo apt update && sudo apt upgrade -y

echo ""
echo "2️⃣  Установка зависимостей..."
sudo apt install -y python3 python3-pip python3-venv git screen curl wget

echo ""
echo "3️⃣  Проверка установки..."
python3 --version
pip3 --version

echo ""
echo "4️⃣  Запуск развертывания..."
# Переход в директорию скриптов
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"
./deploy.sh

echo ""
echo "╔══════════════════════════════════════════════════════╗"
echo "║         ✅ Установка завершена успешно! ✅          ║"
echo "╚══════════════════════════════════════════════════════╝"
echo ""
echo "📝 Следующие шаги:"
echo "   1. Убедитесь, что файл .env настроен правильно"
echo "   2. Проверьте статус: sudo systemctl status vpn-bot"
echo "   3. Просмотрите логи: sudo journalctl -u vpn-bot -f"
echo ""
echo "📚 Документация:"
echo "   • DEPLOYMENT.md - Полное руководство"
echo "   • CHEATSHEET.md - Быстрые команды"
echo ""
