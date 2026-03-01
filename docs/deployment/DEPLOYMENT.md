# 🚀 Развертывание бота на сервере

Полное руководство по переносу Telegram VPN бота на сервер и его обновлению.

## 📋 Содержание

1. [Подготовка сервера](#1-подготовка-сервера)
2. [Установка бота](#2-установка-бота)
3. [Запуск бота](#3-запуск-бота)
4. [Обновление бота](#4-обновление-бота)
5. [Мониторинг и логи](#5-мониторинг-и-логи)
6. [Резервное копирование](#6-резервное-копирование)
7. [Устранение неполадок](#7-устранение-неполадок)

---

## 1. Подготовка сервера

### Требования к серверу

- **ОС**: Ubuntu 20.04/22.04, Debian 11/12, или любой Linux
- **RAM**: минимум 512 MB (рекомендуется 1 GB)
- **Диск**: минимум 1 GB свободного места
- **Python**: 3.8 или новее

### 1.1. Подключение к серверу

```bash
ssh root@ваш-сервер-ip
# или
ssh пользователь@ваш-сервер-ip
```

### 1.2. Обновление системы

```bash
sudo apt update && sudo apt upgrade -y
```

### 1.3. Установка необходимых пакетов

```bash
# Python и утилиты
sudo apt install -y python3 python3-pip python3-venv git screen curl

# Проверка версии Python (должна быть 3.8+)
python3 --version
```

### 1.4. Создание пользователя для бота (рекомендуется)

```bash
# Создание пользователя
sudo useradd -m -s /bin/bash botuser

# Добавление пароля (опционально)
sudo passwd botuser

# Переключение на пользователя
sudo su - botuser
```

---

## 2. Установка бота

### 2.1. Клонирование репозитория

**Вариант А: Если код в Git репозитории**
```bash
cd ~
git clone <ваш-репозиторий-url> vpn-bot
cd vpn-bot
```

**Вариант Б: Загрузка файлов с локального компьютера**

На вашем локальном компьютере:
```bash
# Архивируем проект
cd "d:\tg bot vpn"
tar -czf vpn-bot.tar.gz bot.py config.py database.py xui_api.py requirements.txt *.sh

# Загружаем на сервер
scp vpn-bot.tar.gz пользователь@сервер-ip:~/
```

На сервере:
```bash
cd ~
tar -xzf vpn-bot.tar.gz -C vpn-bot
cd vpn-bot
```

**Вариант В: Использование rsync (удобнее для обновлений)**

На локальном компьютере (если есть Git Bash или WSL):
```bash
rsync -avz --exclude '__pycache__' --exclude '*.pyc' --exclude 'venv' \
  "/d/tg bot vpn/" пользователь@сервер-ip:~/vpn-bot/
```

### 2.2. Создание виртуального окружения

```bash
cd ~/vpn-bot
python3 -m venv venv
source venv/bin/activate
```

### 2.3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 2.4. Настройка конфигурации

Создайте файл `.env`:

```bash
nano .env
```

Вставьте и заполните свои данные:

```env
# Токен Telegram бота
TELEGRAM_BOT_TOKEN=ваш_токен_от_BotFather

# ID администраторов (через запятую)
ADMIN_USER_IDS=ваш_telegram_id

# Настройки 3x-ui панели
XUI_HOST=http://localhost
# или если 3x-ui на другом сервере:
# XUI_HOST=https://ваш-домен.com

XUI_PORT=54321
XUI_USERNAME=admin
XUI_PASSWORD=ваш_пароль

# ID inbound в 3x-ui
INBOUND_ID=1

# Лимиты для новых клиентов
TRAFFIC_LIMIT_GB=50
EXPIRY_DAYS=30
```

Сохраните файл: `Ctrl+X`, затем `Y`, затем `Enter`

### 2.5. Проверка прав доступа

```bash
chmod +x *.sh
chmod 600 .env  # Защита конфиденциальных данных
```

### 2.6. Тестовый запуск

```bash
python src/bot.py
```

Если бот запустился без ошибок, нажмите `Ctrl+C` для остановки.

---

## 3. Запуск бота

### Вариант А: Использование systemd (рекомендуется для production)

#### 3.1. Создание systemd сервиса

```bash
sudo nano /etc/systemd/system/vpn-bot.service
```

Вставьте конфигурацию:

```ini
[Unit]
Description=VPN Telegram Bot
After=network.target

[Service]
Type=simple
User=botuser
WorkingDirectory=/home/botuser/vpn-bot
Environment=PATH=/home/botuser/vpn-bot/venv/bin:/usr/bin
ExecStart=/home/botuser/vpn-bot/venv/bin/python /home/botuser/vpn-bot/src/bot.py
Restart=always
RestartSec=10

# Логи
StandardOutput=append:/home/botuser/vpn-bot/bot.log
StandardError=append:/home/botuser/vpn-bot/bot_error.log

[Install]
WantedBy=multi-user.target
```

**Важно**: Если вы используете другого пользователя или путь, измените `User` и `WorkingDirectory`!

#### 3.2. Активация и запуск сервиса

```bash
# Перезагрузка конфигурации systemd
sudo systemctl daemon-reload

# Включение автозапуска при загрузке системы
sudo systemctl enable vpn-bot

# Запуск бота
sudo systemctl start vpn-bot

# Проверка статуса
sudo systemctl status vpn-bot
```

#### 3.3. Управление сервисом

```bash
# Остановка
sudo systemctl stop vpn-bot

# Перезапуск
sudo systemctl restart vpn-bot

# Просмотр логов
sudo journalctl -u vpn-bot -f

# Просмотр последних 100 строк логов
sudo journalctl -u vpn-bot -n 100
```

### Вариант Б: Использование screen (быстрый вариант)

#### 3.1. Запуск с помощью готового скрипта

```bash
cd ~/vpn-bot
./start_background.sh
```

#### 3.2. Управление через screen

```bash
# Просмотр логов (выход: Ctrl+A, затем D)
screen -r vpn_bot

# Остановка бота
./stop.sh

# Проверка статуса
./status.sh

# Ручная остановка через screen
screen -X -S vpn_bot quit
```

### Вариант В: nohup (простейший вариант)

```bash
# Запуск
cd ~/vpn-bot
nohup python src/bot.py > bot.log 2>&1 &

# Сохраняем PID процесса
echo $! > bot.pid

# Остановка
kill $(cat bot.pid)

# Просмотр логов
tail -f bot.log
```

---

## 4. Обновление бота

### 4.1. Автоматический скрипт обновления

Создайте скрипт `update.sh`:

```bash
nano ~/vpn-bot/update.sh
```

Вставьте:

```bash
#!/bin/bash

echo "🔄 Обновление VPN Telegram Bot..."

# Переход в директорию бота
cd ~/vpn-bot

# Остановка бота
echo "⏸️  Остановка бота..."
if [ -f "/etc/systemd/system/vpn-bot.service" ]; then
    sudo systemctl stop vpn-bot
else
    ./stop.sh 2>/dev/null || pkill -f "python.*bot.py"
fi

# Резервная копия базы данных
echo "💾 Создание резервной копии..."
if [ -f "bot.db" ]; then
    cp bot.db "bot.db.backup.$(date +%Y%m%d_%H%M%S)"
fi

# Обновление кода
echo "📥 Загрузка обновлений..."
if [ -d ".git" ]; then
    git pull
else
    echo "⚠️  Git репозиторий не найден. Загрузите файлы вручную."
fi

# Обновление зависимостей
echo "📦 Обновление зависимостей..."
source venv/bin/activate
pip install -r requirements.txt --upgrade

# Запуск бота
echo "▶️  Запуск бота..."
if [ -f "/etc/systemd/system/vpn-bot.service" ]; then
    sudo systemctl start vpn-bot
    sleep 2
    sudo systemctl status vpn-bot --no-pager
else
    ./start_background.sh
fi

echo "✅ Обновление завершено!"
```

Сделайте скрипт исполняемым:

```bash
chmod +x ~/vpn-bot/update.sh
```

### 4.2. Процесс обновления

#### Метод 1: С помощью Git (если используете репозиторий)

```bash
cd ~/vpn-bot
./update.sh
```

#### Метод 2: Загрузка новых файлов с локального компьютера

На локальном компьютере:
```bash
# Используем rsync для отправки только измененных файлов
rsync -avz --exclude '__pycache__' --exclude '*.pyc' --exclude 'venv' \
  --exclude 'bot.db' --exclude '.env' \
  "/d/tg bot vpn/" пользователь@сервер-ip:~/vpn-bot/
```

На сервере:
```bash
cd ~/vpn-bot

# Остановка бота
sudo systemctl stop vpn-bot  # или ./stop.sh

# Обновление зависимостей (если изменился requirements.txt)
source venv/bin/activate
pip install -r requirements.txt --upgrade

# Запуск бота
sudo systemctl start vpn-bot  # или ./start_background.sh
```

#### Метод 3: Ручное обновление отдельных файлов

```bash
# Загрузите файл на сервер
scp bot.py пользователь@сервер-ip:~/vpn-bot/

# На сервере:
sudo systemctl restart vpn-bot
```

### 4.3. Откат к предыдущей версии

#### Если используете Git:

```bash
cd ~/vpn-bot
sudo systemctl stop vpn-bot  # или ./stop.sh

# Просмотр истории коммитов
git log --oneline

# Откат к конкретному коммиту
git checkout <commit-hash>

# Или откат на один коммит назад
git reset --hard HEAD~1

sudo systemctl start vpn-bot  # или ./start_background.sh
```

#### Если используете резервные копии:

```bash
cd ~/vpn-bot
sudo systemctl stop vpn-bot

# Восстановление из резервной копии
cp bot.db.backup.20260302_120000 bot.db

sudo systemctl start vpn-bot
```

---

## 5. Мониторинг и логи

### 5.1. Просмотр логов

#### Для systemd:

```bash
# Реалтайм логи
sudo journalctl -u vpn-bot -f

# Последние 50 строк
sudo journalctl -u vpn-bot -n 50

# Логи за сегодня
sudo journalctl -u vpn-bot --since today

# Логи за последний час
sudo journalctl -u vpn-bot --since "1 hour ago"

# Файлы логов
tail -f ~/vpn-bot/bot.log
tail -f ~/vpn-bot/bot_error.log
```

#### Для screen:

```bash
# Подключение к сессии
screen -r vpn_bot

# Выход без остановки: Ctrl+A, затем D
```

### 5.2. Проверка статуса

```bash
# systemd
sudo systemctl status vpn-bot

# screen
./status.sh

# Процессы
ps aux | grep bot.py
```

### 5.3. Автоматический мониторинг

Создайте скрипт мониторинга:

```bash
nano ~/check_bot.sh
```

```bash
#!/bin/bash

# Проверка работы бота
if ! pgrep -f "python.*bot.py" > /dev/null; then
    echo "❌ Бот не запущен! Перезапуск..."
    cd ~/vpn-bot
    sudo systemctl restart vpn-bot
    echo "$(date): Бот был перезапущен" >> ~/bot_restart.log
else
    echo "✅ Бот работает нормально"
fi
```

Добавьте в cron для проверки каждые 5 минут:

```bash
chmod +x ~/check_bot.sh
crontab -e
```

Добавьте строку:
```
*/5 * * * * /home/botuser/check_bot.sh
```

---

## 6. Резервное копирование

### 6.1. Скрипт автоматического бэкапа

```bash
nano ~/vpn-bot/backup.sh
```

```bash
#!/bin/bash

BACKUP_DIR=~/vpn-bot-backups
BOT_DIR=~/vpn-bot
DATE=$(date +%Y%m%d_%H%M%S)

# Создание директории для бэкапов
mkdir -p $BACKUP_DIR

# Резервная копия базы данных
if [ -f "$BOT_DIR/bot.db" ]; then
    cp "$BOT_DIR/bot.db" "$BACKUP_DIR/bot.db.$DATE"
    echo "✅ База данных сохранена: bot.db.$DATE"
fi

# Резервная копия .env
if [ -f "$BOT_DIR/.env" ]; then
    cp "$BOT_DIR/.env" "$BACKUP_DIR/.env.$DATE"
    echo "✅ Конфигурация сохранена: .env.$DATE"
fi

# Удаление старых бэкапов (старше 7 дней)
find $BACKUP_DIR -name "bot.db.*" -mtime +7 -delete
find $BACKUP_DIR -name ".env.*" -mtime +7 -delete

echo "✅ Резервное копирование завершено!"
```

```bash
chmod +x ~/vpn-bot/backup.sh
```

### 6.2. Автоматическое резервное копирование

Добавьте в cron (ежедневно в 3:00):

```bash
crontab -e
```

Добавьте:
```
0 3 * * * /home/botuser/vpn-bot/backup.sh
```

### 6.3. Восстановление из резервной копии

```bash
cd ~/vpn-bot
sudo systemctl stop vpn-bot

# Восстановление базы данных
cp ~/vpn-bot-backups/bot.db.20260302_030000 bot.db

sudo systemctl start vpn-bot
```

---

## 7. Устранение неполадок

### 7.1. Бот не запускается

```bash
# Проверка логов
sudo journalctl -u vpn-bot -n 100

# Проверка .env файла
cat .env

# Проверка зависимостей
source venv/bin/activate
pip list

# Ручной запуск для диагностики
cd ~/vpn-bot
source venv/bin/activate
python src/bot.py
```

### 7.2. Ошибки подключения к 3x-ui

```bash
# Проверка доступности панели
curl -I http://localhost:54321

# Проверка настроек в .env
grep XUI .env

# Тест подключения
python3 -c "from xui_api import XUIClient; client = XUIClient()"
```

### 7.3. База данных повреждена

```bash
# Восстановление из резервной копии
cd ~/vpn-bot
sudo systemctl stop vpn-bot
cp ~/vpn-bot-backups/bot.db.latest bot.db
sudo systemctl start vpn-bot

# Или пересоздание базы (потеря данных!)
rm bot.db
sudo systemctl start vpn-bot
```

### 7.4. Высокое использование ресурсов

```bash
# Проверка использования ресурсов
top -p $(pgrep -f "python.*bot.py")

# Проверка размера логов
du -h ~/vpn-bot/*.log
du -h ~/.local/share/journald/

# Очистка старых логов
sudo journalctl --vacuum-time=7d
```

### 7.5. Бот не отвечает на команды

```bash
# Проверка токена
grep TELEGRAM_BOT_TOKEN .env

# Проверка соединения с Telegram
curl -s "https://api.telegram.org/bot<ваш_токен>/getMe"

# Перезапуск
sudo systemctl restart vpn-bot
```

---

## 📝 Чек-лист развертывания

- [ ] Сервер подготовлен (Python, pip, git установлены)
- [ ] Код бота загружен на сервер
- [ ] Виртуальное окружение создано
- [ ] Зависимости установлены
- [ ] Файл .env настроен
- [ ] Тестовый запуск выполнен успешно
- [ ] Создан systemd сервис (или настроен screen)
- [ ] Бот запущен и добавлен в автозагрузку
- [ ] Настроено резервное копирование
- [ ] Настроен мониторинг (опционально)
- [ ] Проверена работа через Telegram

---

## 🔗 Полезные команды

```bash
# Быстрая навигация
alias bot='cd ~/vpn-bot'
alias botlog='sudo journalctl -u vpn-bot -f'
alias botstatus='sudo systemctl status vpn-bot'
alias botrestart='sudo systemctl restart vpn-bot'

# Добавьте в ~/.bashrc для постоянного использования
echo "alias bot='cd ~/vpn-bot'" >> ~/.bashrc
source ~/.bashrc
```

---

## 📚 Дополнительные ресурсы

- [SETUP_GUIDE.md](SETUP_GUIDE.md) - Настройка 3x-ui и Telegram бота
- [QUICKSTART.md](QUICKSTART.md) - Быстрый старт
- [FAQ.md](FAQ.md) - Часто задаваемые вопросы
- [DEVELOPERS.md](DEVELOPERS.md) - Документация для разработчиков

---

## 💡 Советы по безопасности

1. **Никогда не делайте commit .env файла в Git!**
2. Используйте strong пароли для 3x-ui панели
3. Настройте firewall на сервере
4. Регулярно обновляйте систему и зависимости
5. Используйте SSH ключи вместо паролей
6. Ограничьте доступ к серверу только необходимым IP

```bash
# Настройка базового firewall (ufw)
sudo ufw allow ssh
sudo ufw allow 54321/tcp  # 3x-ui панель
sudo ufw enable
```

---

**Готово! Ваш бот развернут и готов к работе! 🎉**

Для обновления просто запускайте `./update.sh` или загружайте новые файлы через `rsync`.
