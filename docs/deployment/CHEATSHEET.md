# 🚀 Шпаргалка по развертыванию и управлению

## Быстрое развертывание

### На сервере (первый раз):

```bash
# 1. Загрузка файлов на сервер
scp -r "/d/tg bot vpn/*" user@server:~/vpn-bot/

# 2. Подключение к серверу
ssh user@server

# 3. Автоматическое развертывание
cd ~/vpn-bot
chmod +x *.sh
./deploy.sh
```

---

## Управление ботом

### Systemd (рекомендуется)

```bash
# Статус
sudo systemctl status vpn-bot

# Запуск
sudo systemctl start vpn-bot

# Остановка
sudo systemctl stop vpn-bot

# Перезапуск
sudo systemctl restart vpn-bot

# Логи (реалтайм)
sudo journalctl -u vpn-bot -f

# Логи (последние 100 строк)
sudo journalctl -u vpn-bot -n 100
```

### Screen (альтернатива)

```bash
# Запуск
./start_background.sh

# Статус
./status.sh

# Остановка
./stop.sh

# Просмотр логов
screen -r vpn_bot
# Выход: Ctrl+A, затем D
```

---

## Обновление

### Способ 1: С Git репозиторием

```bash
cd ~/vpn-bot
./update.sh
```

### Способ 2: Загрузка файлов с компьютера

**На компьютере:**
```bash
rsync -avz --exclude '__pycache__' --exclude 'venv' --exclude 'bot.db' \
  "/d/tg bot vpn/" user@server:~/vpn-bot/
```

**На сервере:**
```bash
cd ~/vpn-bot
sudo systemctl restart vpn-bot
# или
./stop.sh && ./start_background.sh
```

### Способ 3: Обновление одного файла

```bash
# На компьютере
scp bot.py user@server:~/vpn-bot/

# На сервере
sudo systemctl restart vpn-bot
```

---

## Резервное копирование

```bash
# Создание бэкапа
./backup.sh

# Автоматический бэкап (добавить в cron)
crontab -e
# Добавить: 0 3 * * * /home/user/vpn-bot/backup.sh

# Восстановление
cd ~/vpn-bot
sudo systemctl stop vpn-bot
cp backups/bot.db.20260302_120000 bot.db
sudo systemctl start vpn-bot
```

---

## Мониторинг

```bash
# Проверка процесса
ps aux | grep bot.py

# Использование ресурсов
top -p $(pgrep -f "python.*bot.py")

# Размер базы данных
du -h ~/vpn-bot/bot.db

# Размер логов
du -h ~/vpn-bot/*.log
```

---

## Устранение проблем

### Бот не запускается

```bash
# Просмотр ошибок
sudo journalctl -u vpn-bot -n 50

# Ручной запуск для диагностики
cd ~/vpn-bot
source venv/bin/activate
python src/bot.py

# Проверка .env
cat .env | grep -v PASSWORD
```

### Проблемы с 3x-ui

```bash
# Проверка подключения
curl -I http://localhost:54321

# Тест API
curl -X POST http://localhost:54321/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin"}'
```

### База данных повреждена

```bash
# Восстановление из бэкапа
cd ~/vpn-bot
sudo systemctl stop vpn-bot
ls -lh backups/bot.db.*
cp backups/bot.db.[дата] bot.db
sudo systemctl start vpn-bot
```

---

## Полезные алиасы

Добавьте в `~/.bashrc`:

```bash
# Навигация
alias bot='cd ~/vpn-bot'

# Управление
alias botstart='sudo systemctl start vpn-bot'
alias botstop='sudo systemctl stop vpn-bot'
alias botrestart='sudo systemctl restart vpn-bot'
alias botstatus='sudo systemctl status vpn-bot'

# Логи
alias botlog='sudo journalctl -u vpn-bot -f'
alias botlog100='sudo journalctl -u vpn-bot -n 100'

# Обновление
alias botupdate='cd ~/vpn-bot && ./update.sh'

# Бэкап
alias botbackup='cd ~/vpn-bot && ./backup.sh'
```

Применить:
```bash
source ~/.bashrc
```

---

## Быстрые команды

```bash
# Полный цикл обновления
cd ~/vpn-bot && ./backup.sh && ./update.sh

# Просмотр последних ошибок
sudo journalctl -u vpn-bot -p err -n 20

# Очистка логов
sudo journalctl --vacuum-time=7d

# Проверка автозапуска
sudo systemctl is-enabled vpn-bot

# Удаление старых бэкапов вручную
find ~/vpn-bot/backups -name "bot.db.*" -mtime +30 -delete
```

---

## Безопасность

```bash
# Проверка прав на .env
ls -l ~/.vpn-bot/.env
# Должно быть: -rw------- (600)

# Установка правильных прав
chmod 600 ~/vpn-bot/.env

# Базовый firewall
sudo ufw status
sudo ufw allow ssh
sudo ufw allow 54321/tcp
sudo ufw enable

# Проверка открытых портов
sudo netstat -tulpn | grep LISTEN
```

---

## Первоначальная установка на новом сервере

### Полный процесс (copy-paste готово):

```bash
# Обновление системы
sudo apt update && sudo apt upgrade -y

# Установка зависимостей
sudo apt install -y python3 python3-pip python3-venv git screen curl

# Создание пользователя (опционально)
sudo useradd -m -s /bin/bash botuser
sudo su - botuser

# Клонирование или загрузка файлов
# Если Git:
git clone <repo-url> ~/vpn-bot

# Если файлы с компьютера:
# На компьютере: rsync -avz "/d/tg bot vpn/" user@server:~/vpn-bot/

# Развертывание
cd ~/vpn-bot
chmod +x *.sh
./deploy.sh

# Настройка .env
nano .env
# Заполните необходимые данные

# Проверка
sudo systemctl status vpn-bot
```

---

## Ссылки на документацию

- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Полное руководство по развертыванию
- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Настройка 3x-ui и бота
- **[README.md](README.md)** - Основная информация
- **[FAQ.md](FAQ.md)** - Часто задаваемые вопросы

---

## Контакты и поддержка

Если возникли проблемы:
1. Проверьте логи: `sudo journalctl -u vpn-bot -n 100`
2. Изучите FAQ.md
3. Просмотрите DEPLOYMENT.md для детальных инструкций
