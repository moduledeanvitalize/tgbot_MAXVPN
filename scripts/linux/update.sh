#!/bin/bash

# VPN Telegram Bot - Update Script
# Автоматическое обновление бота

echo "🔄 Обновление VPN Telegram Bot..."
echo ""

# Переход в корневую директорию проекта
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/../.."

# Проверка наличия виртуального окружения
if [ ! -d "venv" ]; then
    echo "❌ Виртуальное окружение не найдено!"
    echo "Создание виртуального окружения..."
    python3 -m venv venv
fi

# Остановка бота
echo "⏸️  Остановка бота..."
if [ -f "/etc/systemd/system/vpn-bot.service" ]; then
    echo "Используется systemd сервис..."
    sudo systemctl stop vpn-bot
    SERVICE_MODE=1
elif screen -list | grep -q "vpn_bot"; then
    echo "Используется screen..."
    screen -X -S vpn_bot quit
    SERVICE_MODE=0
else
    echo "Остановка процесса..."
    pkill -f "python.*src/bot.py" 2>/dev/null || true
    SERVICE_MODE=0
fi

sleep 2

# Резервная копия базы данных
echo ""
echo "💾 Создание резервной копии..."
BACKUP_DIR="backups"
mkdir -p "$BACKUP_DIR"
DATE=$(date +%Y%m%d_%H%M%S)

if [ -f "bot.db" ]; then
    cp "bot.db" "$BACKUP_DIR/bot.db.$DATE"
    echo "✅ База данных сохранена: $BACKUP_DIR/bot.db.$DATE"
fi

if [ -f ".env" ]; then
    cp ".env" "$BACKUP_DIR/.env.$DATE"
    echo "✅ Конфигурация сохранена: $BACKUP_DIR/.env.$DATE"
fi

# Удаление старых бэкапов (старше 30 дней)
find "$BACKUP_DIR" -name "bot.db.*" -mtime +30 -delete 2>/dev/null
find "$BACKUP_DIR" -name ".env.*" -mtime +30 -delete 2>/dev/null

# Обновление кода
echo ""
echo "📥 Загрузка обновлений..."
if [ -d ".git" ]; then
    git pull
    if [ $? -eq 0 ]; then
        echo "✅ Код обновлен из Git репозитория"
    else
        echo "⚠️  Ошибка обновления из Git"
    fi
else
    echo "⚠️  Git репозиторий не найден."
    echo "Загрузите новые файлы вручную через scp или rsync"
fi

# Активация виртуального окружения
echo ""
echo "📦 Обновление зависимостей..."
source venv/bin/activate

# Обновление pip
pip install --upgrade pip -q

# Установка/обновление зависимостей
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt --upgrade
    echo "✅ Зависимости обновлены"
else
    echo "⚠️  requirements.txt не найден"
fi

# Проверка .env файла
echo ""
if [ ! -f ".env" ]; then
    echo "⚠️  Файл .env не найден!"
    echo "Создайте файл .env перед запуском бота"
fi

# Запуск бота
echo ""
echo "▶️  Запуск бота..."
if [ $SERVICE_MODE -eq 1 ]; then
    sudo systemctl start vpn-bot
    sleep 3
    echo ""
    sudo systemctl status vpn-bot --no-pager -l
elif [ -f "scripts/linux/start_background.sh" ]; then
    bash scripts/linux/start_background.sh
else
    screen -dmS vpn_bot bash -c "source venv/bin/activate && python src/bot.py"
    echo "✅ Бот запущен в screen сессии"
fi

echo ""
echo "================================================"
echo "✅ Обновление завершено!"
echo "================================================"
echo ""
echo "Полезные команды:"
if [ $SERVICE_MODE -eq 1 ]; then
    echo "  Статус: sudo systemctl status vpn-bot"
    echo "  Логи:   sudo journalctl -u vpn-bot -f"
    echo "  Стоп:   sudo systemctl stop vpn-bot"
else
    echo "  Статус: bash scripts/linux/status.sh"
    echo "  Логи:   screen -r vpn_bot (выход: Ctrl+A+D)"
    echo "  Стоп:   bash scripts/linux/stop.sh"
fi
echo ""
