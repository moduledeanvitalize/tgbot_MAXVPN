# ⚡ ULTRA QUICK GUIDE - Развертывание за 2 минуты

Минимальное руководство для опытных пользователей.

## 🚀 Полный процесс (copy-paste ready)

### На Windows (Git Bash):

```bash
cd "/d/tg bot vpn"

# Загрузка на сервер (замените user и IP)
rsync -avz --exclude '__pycache__' --exclude 'venv' ./ root@192.168.1.100:~/vpn-bot/

# Подключение
ssh root@192.168.1.100
```

### На сервере:

```bash
cd ~/vpn-bot
chmod +x *.sh
./deploy.sh
nano .env  # Заполните настройки
sudo systemctl start vpn-bot
sudo systemctl status vpn-bot
```

**Готово!** ✅

---

## 📝 Минимальный .env

```env
TELEGRAM_BOT_TOKEN=ваш_токен
ADMIN_USER_IDS=ваш_id
XUI_HOST=http://localhost
XUI_PORT=54321
XUI_USERNAME=admin
XUI_PASSWORD=пароль
INBOUND_ID=1
TRAFFIC_LIMIT_GB=50
EXPIRY_DAYS=30
```

---

## 🔄 Обновление за 30 секунд

**Windows:**
```bash
rsync -avz --exclude '__pycache__' --exclude 'venv' --exclude 'bot.db' --exclude '.env' ./ root@IP:~/vpn-bot/
```

**Сервер:**
```bash
ssh root@IP
cd ~/vpn-bot && ./update.sh
```

---

## 📋 Основные команды

```bash
# Статус
sudo systemctl status vpn-bot

# Логи
sudo journalctl -u vpn-bot -f

# Перезапуск
sudo systemctl restart vpn-bot

# Остановка
sudo systemctl stop vpn-bot

# Бэкап
./backup.sh
```

---

## 🔧 Если что-то пошло не так

```bash
# Смотрим ошибки
sudo journalctl -u vpn-bot -n 100

# Тестируем вручную
cd ~/vpn-bot
source venv/bin/activate
python src/bot.py

# Проверяем .env
cat .env
```

---

## 🚨 Частые ошибки

| Ошибка | Решение |
|--------|---------|
| `Bot not starting` | Проверьте TELEGRAM_BOT_TOKEN в .env |
| `Can't connect to 3x-ui` | Проверьте XUI_HOST, XUI_PORT, логин/пароль |
| `Permission denied` | Выполните `chmod +x *.sh` |
| `Module not found` | Переустановите: `pip install -r requirements.txt` |

---

## 📂 Важные файлы

```
~/vpn-bot/
├── bot.py           # Главный файл
├── .env             # НАСТРОЙКИ (не заливать с Windows!)
├── bot.db           # БД (не заливать с Windows!)
├── deploy.sh        # Первая установка
├── update.sh        # Обновление
└── backup.sh        # Резервная копия
```

---

## 🎯 Workflow

```
Редактируйте код на Windows
         ↓
Загрузите rsync на сервер
         ↓
Запустите ./update.sh на сервере
         ↓
Готово! ✅
```

---

## 🔗 Полная документация

Нужны детали? Читайте:
- [DEPLOYMENT.md](DEPLOYMENT.md) - Полное руководство
- [README_SERVER.md](README_SERVER.md) - Для сервера
- [CHEATSHEET.md](CHEATSHEET.md) - Все команды

---

**Время развертывания: 2-5 минут** ⚡

P.S. Используйте [upload_to_server.bat](upload_to_server.bat) для автоматизации загрузки с Windows!
