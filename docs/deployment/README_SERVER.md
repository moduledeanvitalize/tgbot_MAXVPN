# 🚀 Быстрое развертывание на сервере

## TL;DR - Быстрый старт

```bash
# 1. Загрузите проект на сервер
cd ~
git clone <ваш-репозиторий> vpn-bot
# или загрузите файлы через scp/rsync

# 2. Перейдите в директорию
cd vpn-bot

# 3. Запустите автоматическую установку
chmod +x *.sh
./deploy.sh

# 4. Готово! Бот запущен ✅
```

---

## Управление

```bash
# Статус
sudo systemctl status vpn-bot

# Логи
sudo journalctl -u vpn-bot -f

# Перезапуск
sudo systemctl restart vpn-bot

# Остановка
sudo systemctl stop vpn-bot
```

---

## Обновление

```bash
cd ~/vpn-bot
./update.sh
```

---

## Загрузка файлов с компьютера

### Первая загрузка (Windows → Linux)

**На компьютере (PowerShell или Git Bash):**

```bash
# С помощью scp (все файлы)
scp -r "/d/tg bot vpn/*" user@your-server:~/vpn-bot/

# Или с помощью rsync (рекомендуется)
rsync -avz --exclude '__pycache__' --exclude 'venv' --exclude '*.pyc' \
  "/d/tg bot vpn/" user@your-server:~/vpn-bot/
```

**На сервере:**

```bash
cd ~/vpn-bot
chmod +x *.sh
./deploy.sh
```

### Обновление файлов

**На компьютере:**

```bash
# Загрузить только измененные файлы
rsync -avz --exclude '__pycache__' --exclude 'venv' --exclude 'bot.db' --exclude '.env' \
  "/d/tg bot vpn/" user@your-server:~/vpn-bot/
```

**На сервере:**

```bash
cd ~/vpn-bot
sudo systemctl restart vpn-bot
```

---

## Первоначальная настройка .env

После развертывания отредактируйте файл `.env`:

```bash
nano ~/vpn-bot/.env
```

Обязательные параметры:

```env
TELEGRAM_BOT_TOKEN=ваш_токен_от_BotFather
ADMIN_USER_IDS=ваш_telegram_id
XUI_HOST=http://localhost
XUI_PORT=54321
XUI_USERNAME=admin
XUI_PASSWORD=ваш_пароль
INBOUND_ID=1
```

Сохраните: `Ctrl+X` → `Y` → `Enter`

Перезапустите бота:

```bash
sudo systemctl restart vpn-bot
```

---

## Резервное копирование

```bash
# Создать бэкап
./backup.sh

# Восстановить из бэкапа
sudo systemctl stop vpn-bot
cp backups/bot.db.20260302_120000 bot.db
sudo systemctl start vpn-bot
```

---

## Устранение проблем

### Бот не запускается

```bash
# Смотрим ошибки
sudo journalctl -u vpn-bot -n 50

# Ручной тест
cd ~/vpn-bot
source venv/bin/activate
python src/bot.py
```

### Не подключается к 3x-ui

```bash
# Проверяем доступность
curl -I http://localhost:54321

# Проверяем настройки
grep XUI ~/vpn-bot/.env
```

---

## Полезные алиасы

Добавьте в `~/.bashrc`:

```bash
alias bot='cd ~/vpn-bot'
alias botlog='sudo journalctl -u vpn-bot -f'
alias botstatus='sudo systemctl status vpn-bot'
alias botrestart='sudo systemctl restart vpn-bot'
alias botupdate='cd ~/vpn-bot && ./update.sh'
```

Примените:

```bash
source ~/.bashrc
```

---

## 📚 Подробная документация

Для детальной информации смотрите:

- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Полное руководство по развертыванию
- **[CHEATSHEET.md](CHEATSHEET.md)** - Все команды в одном месте
- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Настройка 3x-ui
- **[FAQ.md](FAQ.md)** - Часто задаваемые вопросы

---

## Архитектура развертывания

```
┌─────────────────────────────────────────┐
│          Ваш Сервер (VPS/Dedicated)    │
│                                         │
│  ┌───────────────┐   ┌──────────────┐  │
│  │  VPN Bot      │   │   3x-ui      │  │
│  │  (systemd)    │──▶│   Panel      │  │
│  └───────────────┘   └──────────────┘  │
│         │                    │          │
│         │                    │          │
│         ▼                    ▼          │
│  ┌───────────────┐   ┌──────────────┐  │
│  │   SQLite DB   │   │  VPN Server  │  │
│  └───────────────┘   └──────────────┘  │
└─────────────────────────────────────────┘
           │                    │
           │                    │
           ▼                    ▼
    Telegram Users ────▶ VPN Connection
```

---

## Безопасность

```bash
# Настройка firewall
sudo ufw allow ssh
sudo ufw allow 54321/tcp
sudo ufw enable

# Защита .env файла
chmod 600 ~/vpn-bot/.env

# Проверка прав
ls -la ~/vpn-bot/.env
# Должно быть: -rw------- (только владелец может читать/писать)
```

---

## Мониторинг

```bash
# Проверка работы
ps aux | grep bot.py

# Использование ресурсов
top -p $(pgrep -f "python.*bot.py")

# Размер базы
du -h ~/vpn-bot/bot.db

# Автоматическая проверка каждые 5 минут
crontab -e
# Добавьте:
*/5 * * * * pgrep -f "python.*bot.py" || systemctl restart vpn-bot
```

---

## Варианты запуска

### Вариант 1: systemd (рекомендуется)

✅ Автозапуск при перезагрузке  
✅ Автоматический перезапуск при сбое  
✅ Централизованное логирование  
✅ Простое управление через systemctl  

### Вариант 2: screen

✅ Быстрая установка  
✅ Легкий просмотр логов  
❌ Нет автозапуска  
❌ Останавливается при перезагрузке  

### Вариант 3: nohup

✅ Самый простой  
❌ Нет автозапуска  
❌ Сложное управление  
❌ Не рекомендуется для production  

**Рекомендация**: Используйте systemd для production сервера.

---

## Производительность

**Минимальные требования:**
- CPU: 1 ядро
- RAM: 512 MB
- Диск: 1 GB

**Рекомендуемые:**
- CPU: 2 ядра
- RAM: 1-2 GB
- Диск: 5-10 GB

**Для больших нагрузок (1000+ пользователей):**
- CPU: 4+ ядер
- RAM: 4+ GB
- Диск: 20+ GB

---

🎉 **Готово! Ваш VPN бот работает на сервере!**

Если возникли проблемы, смотрите полную документацию в [DEPLOYMENT.md](DEPLOYMENT.md)
