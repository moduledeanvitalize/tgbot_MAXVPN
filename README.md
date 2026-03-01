# Telegram Bot для автоматического управления VPN клиентами в 3x-ui

Telegram бот для автоматического создания и управления VPN клиентами через панель 3x-ui. Бот автоматически создает уникальную конфигурацию для каждого нового пользователя.

## 📚 Документация

- **[START_HERE.md](START_HERE.md)** - 👋 Начните отсюда
- **[INDEX.md](INDEX.md)** - 🗺️ Полная карта документации
- **[STRUCTURE.md](STRUCTURE.md)** - 📁 Описание структуры проекта

**Быстрый старт и настройка:**
- **[docs/setup/](docs/setup/)** - 📂 Раздел настройки
  - [QUICKSTART.md](docs/setup/QUICKSTART.md) - Быстрый старт (5 минут)
  - [SETUP_GUIDE.md](docs/setup/SETUP_GUIDE.md) - Подробная инструкция
  - [CHECKLIST.md](docs/setup/CHECKLIST.md) - Чеклист установки
  - [FAQ.md](docs/setup/FAQ.md) - Часто задаваемые вопросы

**Развертывание на сервере:**
- **[docs/deployment/](docs/deployment/)** - 📂 Раздел развертывания
  - [ULTRA_QUICK_GUIDE.md](docs/deployment/ULTRA_QUICK_GUIDE.md) - ⚡ 2 минуты
  - [README_SERVER.md](docs/deployment/README_SERVER.md) - 🚀 Краткое руководство
  - [DEPLOYMENT.md](docs/deployment/DEPLOYMENT.md) - 📖 Полное руководство
  - [DEPLOYMENT_DIAGRAM.md](docs/deployment/DEPLOYMENT_DIAGRAM.md) - 🗺️ Схемы
  - [UPLOAD_FROM_WINDOWS.md](docs/deployment/UPLOAD_FROM_WINDOWS.md) - 📤 Загрузка
  - [CHEATSHEET.md](docs/deployment/CHEATSHEET.md) - 📋 Шпаргалка

**Для разработчиков:**
- **[docs/development/](docs/development/)** - 📂 Раздел разработки
  - [DEVELOPERS.md](docs/development/DEVELOPERS.md) - API и архитектура
  - [CONTRIBUTING.md](docs/development/CONTRIBUTING.md) - Вклад в проект

**Другие разделы:**
- **[docs/](docs/)** - 📚 Центр документации со всеми разделами

## Возможности

- 🚀 Автоматическое создание VPN клиента для нового пользователя
- 📊 Просмотр статистики использования трафика
- 📱 Генерация QR кодов для быстрого подключения  
- 👨‍💼 Админ панель для управления пользователями
- 💾 Хранение данных в локальной SQLite базе
- 🔐 Настройка лимитов трафика и срока действия
- 📈 Статистика по всем пользователям

## Требования

- Python 3.8+
- Панель 3x-ui (установленная и настроенная)
- Telegram Bot Token (получить у [@BotFather](https://t.me/BotFather))

## Установка

### 1. Клонирование репозитория

```bash
git clone <ваш-репозиторий>
cd "tg bot vpn"
```

### 2. Установка зависимостей

```bash
pip install -r requirements.txt

# Или используйте готовые скрипты:
# Windows: scripts\windows\install.bat
# Linux: pip install -r requirements.txt
```

### 3. Настройка

Создайте файл `.env` на основе `.env.example`:

```bash
copy .env.example .env
```

Откройте `.env` и заполните необходимые параметры:

```env
# Токен вашего Telegram бота (получить у @BotFather)
TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz

# ID администраторов (через запятую). Узнать свой ID можно у @userinfobot
ADMIN_USER_IDS=123456789,987654321

# Адрес вашей панели 3x-ui
XUI_HOST=https://your-server.com
XUI_PORT=54321

# Данные для входа в панель 3x-ui
XUI_USERNAME=admin
XUI_PASSWORD=admin

# ID inbound в 3x-ui (можно посмотреть в панели)
INBOUND_ID=1

# Лимит трафика для новых клиентов (в GB)
TRAFFIC_LIMIT_GB=50

# Срок действия для новых клиентов (в днях)
EXPIRY_DAYS=30
```

### 4. Настройка 3x-ui

1. Откройте панель 3x-ui
2. Перейдите в раздел "Inbounds"
3. Создайте или выберите существующий Inbound
4. Запомните его ID (число в первой колонке) - укажите его в `.env` как `INBOUND_ID`

## Запуск

```bash
python src/bot.py
# или используйте скрипты:
# Windows: scripts\windows\start.bat
# Linux: bash scripts/linux/start.sh
```

Бот запустится и будет ожидать сообщений от пользователей.

### Запуск в фоновом режиме (Windows)

Создайте файл `start.bat`:

```batch
@echo off
pythonw bot.py
```

Запустите `start.bat` для запуска бота в фоновом режиме.

### Запуск в фоновом режиме (Linux/Screen)

```bash
screen -S vpn_bot
python src/bot.py
# Нажмите Ctrl+A+D для выхода из screen
```

Вернуться к боту:
```bash
screen -r vpn_bot
```

### Запуск через systemd (Linux)

Создайте файл `/etc/systemd/system/vpn-bot.service`:

```ini
[Unit]
Description=VPN Telegram Bot
After=network.target

[Service]
Type=simple
User=your_user
WorkingDirectory=/path/to/tg bot vpn
Environment="PATH=/usr/bin:/usr/local/bin"
ExecStart=/usr/bin/python3 bot.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Запустите сервис:

```bash
sudo systemctl daemon-reload
sudo systemctl enable vpn-bot
sudo systemctl start vpn-bot
```

Проверка статуса:
```bash
sudo systemctl status vpn-bot
```

## Использование

### Для пользователей

1. Найдите бота в Telegram
2. Нажмите `/start`
3. Нажмите "🚀 Создать VPN"
4. Получите конфигурацию и QR код
5. Добавьте конфигурацию в приложение VPN

### Рекомендуемые приложения

- **Android**: V2RayNG, V2Ray
- **iOS**: Shadowrocket, Quantumult
- **Windows**: V2RayN, Clash for Windows
- **macOS**: V2RayU, ClashX

### Для администраторов

Администраторы (указанные в `ADMIN_USER_IDS`) имеют доступ к панели администратора:

- 📊 Статистика - общая информация о пользователях
- 👥 Все пользователи - список всех активных клиентов

## Структура проекта

```
tg bot vpn/
├── bot.py              # Основной файл бота
├── xui_api.py          # Клиент для работы с 3x-ui API
├── database.py         # Работа с базой данных
├── config.py           # Конфигурация
├── requirements.txt    # Зависимости Python
├── .env               # Конфигурационный файл (создать вручную)
├── .env.example       # Пример конфигурации
├── vpn_users.db       # База данных (создается автоматически)
└── README.md          # Документация
```

## Безопасность

⚠️ **Важно:**

1. Никогда не публикуйте файл `.env` в открытом доступе
2. Используйте сложные пароли для панели 3x-ui
3. Ограничьте доступ к панели 3x-ui по IP (если возможно)
4. Регулярно обновляйте зависимости: `pip install -r requirements.txt --upgrade`
5. Храните резервные копии базы данных `vpn_users.db`

## Troubleshooting

### Бот не отвечает

1. Проверьте правильность `TELEGRAM_BOT_TOKEN`
2. Убедитесь, что бот запущен: проверьте процесс Python
3. Проверьте логи на наличие ошибок

### Ошибка подключения к 3x-ui

1. Проверьте доступность панели: откройте `XUI_HOST:XUI_PORT` в браузере
2. Проверьте правильность `XUI_USERNAME` и `XUI_PASSWORD`
3. Убедитесь, что `INBOUND_ID` существует в панели

### Ошибка создания клиента

1. Проверьте, что Inbound настроен и активен
2. Проверьте лимиты в панели 3x-ui
3. Проверьте логи бота для детальной информации

### База данных повреждена

Если возникли проблемы с БД, создайте резервную копию и удалите файл:

```bash
copy vpn_users.db vpn_users.db.backup
del vpn_users.db
python src/bot.py
```

## API 3x-ui

Бот использует следующие endpoints 3x-ui API:

- `POST /login` - авторизация
- `GET /panel/api/inbounds/get/{id}` - получение информации о inbound
- `POST /panel/api/inbounds/update/{id}` - обновление inbound (добавление клиента)
- `GET /panel/api/inbounds/getClientTraffics/{email}` - статистика клиента

## Лицензия

MIT License

## Поддержка

Если у вас возникли вопросы или проблемы:

1. Проверьте раздел Troubleshooting выше
2. Откройте Issue в репозитории
3. Свяжитесь с разработчиком

## Changelog

### v1.0.0 (2026-02-27)
- Базовый функционал создания VPN клиентов
- Интеграция с 3x-ui API
- Админ панель
- Генерация QR кодов
- Статистика использования
