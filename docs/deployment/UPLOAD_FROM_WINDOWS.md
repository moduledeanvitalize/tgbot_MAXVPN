# 📤 Загрузка бота на сервер с Windows

Руководство для пользователей Windows по загрузке бота на Linux сервер.

## 🔧 Необходимые инструменты

### Вариант 1: Git Bash (Рекомендуется)
- Скачайте: https://git-scm.com/download/win
- Устанавливает Git + Unix-утилиты (rsync, ssh, scp)

### Вариант 2: WSL (Windows Subsystem for Linux)
```powershell
# PowerShell от администратора
wsl --install
```

### Вариант 3: WinSCP + PuTTY
- WinSCP: https://winscp.net/
- PuTTY: https://www.putty.org/

---

## 📁 Метод 1: Git Bash + rsync (Лучший)

### Первая загрузка

Откройте **Git Bash** в папке проекта:

```bash
# Перейдите в директорию проекта
cd "/d/tg bot vpn"

# Загрузка всех файлов
rsync -avz --progress \
  --exclude '__pycache__' \
  --exclude '*.pyc' \
  --exclude 'venv' \
  --exclude '.git' \
  ./ user@your-server-ip:~/vpn-bot/

# Пример с реальными данными:
rsync -avz --progress \
  --exclude '__pycache__' \
  --exclude 'venv' \
  ./ root@192.168.1.100:~/vpn-bot/
```

### Обновление (только измененные файлы)

```bash
cd "/d/tg bot vpn"

# Обновление без базы данных и .env
rsync -avz --progress \
  --exclude '__pycache__' \
  --exclude 'venv' \
  --exclude 'bot.db' \
  --exclude '.env' \
  ./ user@your-server-ip:~/vpn-bot/
```

**Преимущества:**
- ✅ Загружает только измененные файлы
- ✅ Показывает прогресс
- ✅ Быстро и эффективно
- ✅ Сохраняет права доступа

---

## 📁 Метод 2: Git Bash + scp

### Загрузка всей папки

```bash
cd "/d/tg bot vpn"

# Архивирование
tar -czf vpn-bot.tar.gz \
  --exclude='__pycache__' \
  --exclude='venv' \
  --exclude='.git' \
  bot.py config.py database.py xui_api.py requirements.txt *.sh *.md .env.example

# Загрузка
scp vpn-bot.tar.gz user@your-server-ip:~/

# На сервере распаковать:
# ssh user@your-server-ip
# mkdir -p ~/vpn-bot
# tar -xzf vpn-bot.tar.gz -C ~/vpn-bot/
```

### Загрузка отдельных файлов

```bash
# Один файл
scp bot.py user@your-server-ip:~/vpn-bot/

# Несколько файлов
scp bot.py config.py database.py user@your-server-ip:~/vpn-bot/

# Все Python файлы
scp *.py user@your-server-ip:~/vpn-bot/
```

---

## 📁 Метод 3: WinSCP (GUI - графический интерфейс)

### Настройка соединения

1. Откройте WinSCP
2. Создайте новое соединение:
   - **Протокол**: SFTP или SCP
   - **Хост**: IP вашего сервера
   - **Порт**: 22
   - **Пользователь**: ваш логин
   - **Пароль**: ваш пароль

3. Нажмите "Войти"

### Загрузка файлов

1. Слева: найдите `D:\tg bot vpn`
2. Справа: перейдите в `/home/user/vpn-bot` (создайте папку если нужно)
3. Выделите файлы слева
4. Перетащите на правую сторону

**Файлы для загрузки:**
- `bot.py`
- `config.py`
- `database.py`
- `xui_api.py`
- `requirements.txt`
- `.env.example`
- Все `*.sh` файлы
- Все `*.md` файлы

**НЕ загружайте:**
- `__pycache__/`
- `venv/`
- `bot.db` (при обновлении)
- `.env` (при обновлении - для сохранения настроек)

---

## 📁 Метод 4: PowerShell + OpenSSH

Windows 10/11 имеет встроенный SSH клиент.

### Загрузка с помощью scp

```powershell
# Переход в папку проекта
cd "D:\tg bot vpn"

# Загрузка всех файлов
scp -r * user@your-server-ip:~/vpn-bot/

# Загрузка конкретных файлов
scp bot.py config.py database.py user@your-server-ip:~/vpn-bot/
```

### Загрузка с помощью PSCP (PuTTY)

```powershell
# Установите PuTTY, затем:
cd "D:\tg bot vpn"

# Загрузка папки
pscp -r * user@your-server-ip:~/vpn-bot/

# Загрузка файла
pscp bot.py user@your-server-ip:~/vpn-bot/
```

---

## 🔐 Настройка SSH ключей (без пароля)

### Генерация ключа (Git Bash)

```bash
# Генерация SSH ключа
ssh-keygen -t rsa -b 4096 -C "your_email@example.com"

# Нажмите Enter 3 раза (сохранит в ~/.ssh/id_rsa)

# Копирование на сервер
ssh-copy-id user@your-server-ip

# Или вручную:
cat ~/.ssh/id_rsa.pub | ssh user@your-server-ip "mkdir -p ~/.ssh && cat >> ~/.ssh/authorized_keys"
```

### Теперь можете подключаться без пароля:

```bash
ssh user@your-server-ip
rsync -avz ./ user@your-server-ip:~/vpn-bot/
```

---

## 📋 Полный процесс развертывания

### Шаг 1: Подготовка на Windows

```bash
# Git Bash
cd "/d/tg bot vpn"

# Проверка файлов
ls -la

# Проверка .env.example
cat .env.example
```

### Шаг 2: Загрузка на сервер

```bash
# Загрузка через rsync
rsync -avz --progress \
  --exclude '__pycache__' \
  --exclude 'venv' \
  ./ user@your-server-ip:~/vpn-bot/
```

### Шаг 3: Подключение к серверу

```bash
ssh user@your-server-ip
```

### Шаг 4: Развертывание на сервере

```bash
cd ~/vpn-bot
chmod +x *.sh
./deploy.sh
```

### Шаг 5: Настройка .env

```bash
nano .env
# Заполните все параметры
# Ctrl+X -> Y -> Enter
```

### Шаг 6: Запуск

```bash
sudo systemctl start vpn-bot
sudo systemctl status vpn-bot
```

---

## 🔄 Процесс обновления

### На Windows (Git Bash):

```bash
cd "/d/tg bot vpn"

# Обновите код (например, bot.py)

# Загрузите изменения
rsync -avz --progress \
  --exclude '__pycache__' \
  --exclude 'venv' \
  --exclude 'bot.db' \
  --exclude '.env' \
  ./ user@your-server-ip:~/vpn-bot/
```

### На сервере:

```bash
ssh user@your-server-ip
cd ~/vpn-bot
./update.sh
```

---

## 📝 Создание bat файла для автоматизации

Создайте файл `upload_to_server.bat`:

```batch
@echo off
echo ================================================
echo Загрузка VPN бота на сервер...
echo ================================================
echo.

REM Настройте эти переменные
set SERVER_USER=root
set SERVER_IP=192.168.1.100
set SERVER_PATH=~/vpn-bot

REM Используем Git Bash для rsync
"C:\Program Files\Git\bin\bash.exe" -c "cd '/d/tg bot vpn' && rsync -avz --progress --exclude '__pycache__' --exclude 'venv' --exclude 'bot.db' --exclude '.env' ./ %SERVER_USER%@%SERVER_IP%:%SERVER_PATH%/"

echo.
echo ================================================
echo Загрузка завершена!
echo ================================================
echo.
echo Подключитесь к серверу и перезапустите бота:
echo ssh %SERVER_USER%@%SERVER_IP%
echo cd %SERVER_PATH% && sudo systemctl restart vpn-bot
echo.
pause
```

Теперь просто запускайте `upload_to_server.bat` для загрузки файлов!

---

## 🔍 Проверка загрузки

После загрузки проверьте на сервере:

```bash
ssh user@your-server-ip

# Проверка файлов
ls -la ~/vpn-bot/

# Должны быть:
# bot.py
# config.py
# database.py
# xui_api.py
# requirements.txt
# .env.example
# *.sh
# *.md

# Проверка прав на скрипты
ls -la ~/vpn-bot/*.sh
# Должно быть -rwxr-xr-x
```

---

## ⚠️ Частые ошибки

### Ошибка: "Permission denied"

```bash
# Убедитесь, что у вас есть права:
ssh user@your-server-ip "ls -la ~/"
```

### Ошибка: "rsync: command not found"

```bash
# Установите Git Bash:
# https://git-scm.com/download/win
```

### Ошибка: "Connection refused"

```bash
# Проверьте доступность сервера:
ping your-server-ip

# Проверьте SSH соединение:
ssh user@your-server-ip
```

### Файлы не обновляются

```bash
# Используйте --delete для удаления старых файлов:
rsync -avz --delete --progress \
  --exclude '__pycache__' \
  --exclude 'venv' \
  ./ user@your-server-ip:~/vpn-bot/
```

---

## 📞 Полезные команды Windows

```powershell
# PowerShell: Проверка IP сервера
Test-Connection -ComputerName your-server-ip -Count 2

# Проверка SSH соединения
ssh -v user@your-server-ip

# Просмотр сохраненных SSH ключей
dir ~\.ssh\

# Тест загрузки файла
echo "test" > test.txt
scp test.txt user@your-server-ip:~/
```

---

## 🎯 Рекомендуемый workflow

1. **Разработка**: Работаете с кодом в Windows
2. **Тестирование**: Тестируете локально на Windows
3. **Загрузка**: Используете rsync для загрузки на сервер
4. **Развертывание**: Запускаете `./update.sh` на сервере
5. **Проверка**: Смотрите логи `sudo journalctl -u vpn-bot -f`

---

## 📚 Дополнительные ресурсы

- [DEPLOYMENT.md](DEPLOYMENT.md) - Полное руководство по развертыванию
- [CHEATSHEET.md](CHEATSHEET.md) - Шпаргалка команд
- [README_SERVER.md](README_SERVER.md) - Быстрое руководство для сервера

---

💡 **Совет**: Создайте bat файл для автоматизации загрузки и сохраните время!
