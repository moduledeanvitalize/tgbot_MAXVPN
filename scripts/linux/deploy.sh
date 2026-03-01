#!/bin/bash

# VPN Telegram Bot - Initial Deployment Script
# Первоначальное развертывание бота на сервере

set -e  # Остановка при ошибке

echo "🚀 Развертывание VPN Telegram Bot"
echo "═══════════════════════════════════════"
echo ""

# Определение директории и переход в корень проекта
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/../.."

# Проверка ОС
if [[ "$OSTYPE" != "linux-gnu"* ]]; then
    echo "⚠️  Этот скрипт предназначен для Linux"
    echo "Для Windows используйте start.bat"
    exit 1
fi

# Проверка Python
echo "1️⃣  Проверка Python..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 не найден!"
    echo "Установите Python3: sudo apt install python3 python3-pip python3-venv"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
echo "✅ Python $PYTHON_VERSION установлен"

# Установка дополнительных пакетов
echo ""
echo "2️⃣  Проверка зависимостей системы..."
MISSING_PACKAGES=""

if ! command -v screen &> /dev/null; then
    MISSING_PACKAGES="$MISSING_PACKAGES screen"
fi

if ! command -v git &> /dev/null; then
    MISSING_PACKAGES="$MISSING_PACKAGES git"
fi

if ! command -v curl &> /dev/null; then
    MISSING_PACKAGES="$MISSING_PACKAGES curl"
fi

if [ -n "$MISSING_PACKAGES" ]; then
    echo "⚠️  Отсутствующие пакеты:$MISSING_PACKAGES"
    read -p "Установить их? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        sudo apt update
        sudo apt install -y $MISSING_PACKAGES
    fi
fi

echo "✅ Системные зависимости готовы"

# Создание виртуального окружения
echo ""
echo "3️⃣  Настройка виртуального окружения..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ Виртуальное окружение создано"
else
    echo "✅ Виртуальное окружение уже существует"
fi

source venv/bin/activate

# Обновление pip
pip install --upgrade pip -q

# Установка зависимостей
echo ""
echo "4️⃣  Установка зависимостей Python..."
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
    echo "✅ Зависимости установлены"
else
    echo "❌ requirements.txt не найден!"
    exit 1
fi

# Настройка конфигурации
echo ""
echo "5️⃣  Настройка конфигурации..."
if [ ! -f ".env" ]; then
    echo "⚠️  Файл .env не найден!"
    
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo "✅ Создан .env из .env.example"
    fi
    
    echo ""
    echo "⚠️  ВАЖНО: Отредактируйте файл .env перед запуском!"
    echo ""
    echo "Необходимо заполнить:"
    echo "  - TELEGRAM_BOT_TOKEN (получить у @BotFather)"
    echo "  - ADMIN_USER_IDS (ваш Telegram ID)"
    echo "  - XUI_HOST, XUI_PORT, XUI_USERNAME, XUI_PASSWORD"
    echo "  - INBOUND_ID"
    echo ""
    read -p "Отредактировать .env сейчас? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        ${EDITOR:-nano} .env
    fi
else
    echo "✅ Файл .env существует"
fi

# Установка прав на выполнение для скриптов
echo ""
echo "6️⃣  Настройка прав доступа..."
chmod +x scripts/linux/*.sh 2>/dev/null || true
chmod +x scripts/windows/*.bat 2>/dev/null || true
chmod 600 .env 2>/dev/null || true
echo "✅ Права настроены"

# Создание директории для бэкапов
mkdir -p backups
echo "✅ Директория для резервных копий создана"

# Тестовый запуск
echo ""
echo "7️⃣  Тестирование конфигурации..."
echo ""
read -p "Запустить бота в тестовом режиме? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo ""
    echo "Запуск бота... (Ctrl+C для остановки)"
    echo ""
    python src/bot.py &
    BOT_PID=$!
    
    sleep 5
    
    if ps -p $BOT_PID > /dev/null; then
        echo ""
        echo "✅ Бот успешно запущен!"
        kill $BOT_PID 2>/dev/null
        wait $BOT_PID 2>/dev/null
        echo "✅ Тестовый запуск завершен"
    else
        echo ""
        echo "❌ Бот не запустился. Проверьте конфигурацию в .env"
        exit 1
    fi
fi

# Предложение настроить systemd сервис
echo ""
echo "8️⃣  Настройка автозапуска..."
echo ""
echo "Выберите режим запуска:"
echo "  1) systemd service (рекомендуется для production)"
echo "  2) screen (простой вариант)"
echo "  3) Пропустить (запущу вручную)"
echo ""
read -p "Ваш выбор [1-3]: " -n 1 -r
echo

case $REPLY in
    1)
        echo ""
        echo "Создание systemd сервиса..."
        CURRENT_USER=$(whoami)
        WORKING_DIR=$(pwd)
        
        SERVICE_FILE="/etc/systemd/system/vpn-bot.service"
        
        sudo tee $SERVICE_FILE > /dev/null <<EOF
[Unit]
Description=VPN Telegram Bot
After=network.target

[Service]
Type=simple
User=$CURRENT_USER
WorkingDirectory=$WORKING_DIR
Environment=PATH=$WORKING_DIR/venv/bin:/usr/bin
ExecStart=$WORKING_DIR/venv/bin/python $WORKING_DIR/src/bot.py
Restart=always
RestartSec=10

StandardOutput=append:$WORKING_DIR/bot.log
StandardError=append:$WORKING_DIR/bot_error.log

[Install]
WantedBy=multi-user.target
EOF
        
        sudo systemctl daemon-reload
        sudo systemctl enable vpn-bot
        sudo systemctl start vpn-bot
        
        sleep 2
        
        echo ""
        sudo systemctl status vpn-bot --no-pager
        ;;
    2)
        echo ""
        bash scripts/linux/start_background.sh
        ;;
    3)
        echo ""
        echo "Пропущено. Запустите бота вручную:"
        echo "  bash scripts/linux/start.sh  или  bash scripts/linux/start_background.sh"
        ;;
esac

# Финальная информация
echo ""
echo "═══════════════════════════════════════"
echo "✅ Развертывание завершено!"
echo "═══════════════════════════════════════"
echo ""
echo "📝 Полезные команды:"
echo ""

if [ -f "/etc/systemd/system/vpn-bot.service" ]; then
    echo "Управление (systemd):"
    echo "  sudo systemctl status vpn-bot   # Статус"
    echo "  sudo systemctl restart vpn-bot  # Перезапуск"
    echo "  sudo systemctl stop vpn-bot     # Остановка"
    echo "  sudo journalctl -u vpn-bot -f   # Логи"
else
    echo "Управление (screen):"
    echo "  bash scripts/linux/status.sh          # Статус"
    echo "  bash scripts/linux/stop.sh            # Остановка"
    echo "  screen -r vpn_bot    # Просмотр логов"
fi

echo ""
echo "Обслуживание:"
echo "  bash scripts/linux/update.sh   # Обновление бота"
echo "  bash scripts/linux/backup.sh   # Резервная копия"
echo ""
echo "📚 Документация:"
echo "  DEPLOYMENT.md - Полное руководство по развертыванию"
echo "  SETUP_GUIDE.md - Настройка 3x-ui"
echo "  README.md - Общая информация"
echo ""
echo "🎉 Готово! Бот развернут и работает!"
echo ""
