#!/bin/bash

# VPN Telegram Bot - Backup Script
# Резервное копирование базы данных и конфигурации

echo "💾 Резервное копирование VPN Telegram Bot..."
echo ""

# Определение директорий и переход в корень проекта
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BOT_DIR="$SCRIPT_DIR/../.."
cd "$BOT_DIR"
BACKUP_DIR="$BOT_DIR/backups"
DATE=$(date +%Y%m%d_%H%M%S)

# Создание директории для бэкапов
mkdir -p "$BACKUP_DIR"

# Счетчик успешных операций
SUCCESS_COUNT=0

# Резервная копия базы данных
if [ -f "$BOT_DIR/bot.db" ]; then
    cp "$BOT_DIR/bot.db" "$BACKUP_DIR/bot.db.$DATE"
    DB_SIZE=$(du -h "$BOT_DIR/bot.db" | cut -f1)
    echo "✅ База данных сохранена: bot.db.$DATE ($DB_SIZE)"
    ((SUCCESS_COUNT++))
else
    echo "⚠️  База данных не найдена: bot.db"
fi

# Резервная копия .env
if [ -f "$BOT_DIR/.env" ]; then
    cp "$BOT_DIR/.env" "$BACKUP_DIR/.env.$DATE"
    echo "✅ Конфигурация сохранена: .env.$DATE"
    ((SUCCESS_COUNT++))
else
    echo "⚠️  Конфигурация не найдена: .env"
fi

# Резервная копия логов (если существуют)
if [ -f "$BOT_DIR/bot.log" ]; then
    cp "$BOT_DIR/bot.log" "$BACKUP_DIR/bot.log.$DATE"
    LOG_SIZE=$(du -h "$BOT_DIR/bot.log" | cut -f1)
    echo "✅ Логи сохранены: bot.log.$DATE ($LOG_SIZE)"
    ((SUCCESS_COUNT++))
fi

# Информация о старых бэкапах
OLD_BACKUPS=$(find "$BACKUP_DIR" -name "bot.db.*" -mtime +7 | wc -l)
if [ $OLD_BACKUPS -gt 0 ]; then
    echo ""
    echo "🗑️  Найдено старых резервных копий (>7 дней): $OLD_BACKUPS"
    echo "Удаление старых копий..."
    
    find "$BACKUP_DIR" -name "bot.db.*" -mtime +7 -delete
    find "$BACKUP_DIR" -name ".env.*" -mtime +7 -delete
    find "$BACKUP_DIR" -name "bot.log.*" -mtime +7 -delete
    
    echo "✅ Старые копии удалены"
fi

# Статистика
echo ""
echo "═══════════════════════════════════════"
if [ $SUCCESS_COUNT -gt 0 ]; then
    echo "✅ Резервное копирование завершено!"
    echo "   Сохранено объектов: $SUCCESS_COUNT"
else
    echo "⚠️  Нет данных для резервного копирования"
fi

TOTAL_BACKUPS=$(ls -1 "$BACKUP_DIR"/bot.db.* 2>/dev/null | wc -l)
BACKUP_SIZE=$(du -sh "$BACKUP_DIR" 2>/dev/null | cut -f1)

echo "   Всего резервных копий: $TOTAL_BACKUPS"
echo "   Размер директории: $BACKUP_SIZE"
echo "═══════════════════════════════════════"
echo ""

# Список последних бэкапов
echo "Последние резервные копии:"
ls -lht "$BACKUP_DIR" | head -n 6
