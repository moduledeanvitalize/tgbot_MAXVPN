# VPN Telegram Bot - Навигация по документации

> **✨ Новое:** Проект реорганизован! Все файлы теперь в логических папках. См. [STRUCTURE.md](STRUCTURE.md)

## 🚀 Быстрый старт

Новичок? Начните отсюда:
1. [START_HERE.md](START_HERE.md) - 👋 Начните отсюда
2. [docs/setup/QUICKSTART.md](docs/setup/QUICKSTART.md) - Быстрый старт за 5 минут

---

## 📁 Структура проекта

```
tg bot vpn/
├── 📄 README.md              # Главная документация
├── 📄 START_HERE.md          # Точка входа для новичков
├── 📄 INDEX.md               # Навигация (этот файл)
├── 📄 requirements.txt       # Python зависимости
├── 📄 .env.example           # Пример конфигурации
├── 📄 LICENSE                # MIT лицензия
│
├── 📂 src/                   # Исходный код
│   ├── bot.py                # Главный файл бота
│   ├── config.py             # Конфигурация
│   ├── database.py           # Работа с БД
│   └── xui_api.py            # API клиент для 3x-ui
│
├── 📂 scripts/               # Скрипты запуска и управления
│   ├── windows/              # Скрипты для Windows
│   │   ├── install.bat       # Установка зависимостей
│   │   ├── start.bat         # Запуск бота
│   │   ├── stop.bat          # Остановка бота
│   │   └── upload_to_server.bat  # Загрузка на сервер
│   │
│   └── linux/                # Скрипты для Linux
│       ├── install_server.sh # Полная установка
│       ├── deploy.sh         # Развертывание
│       ├── update.sh         # Обновление
│       ├── backup.sh         # Резервное копирование
│       ├── start.sh          # Запуск
│       ├── start_background.sh # Запуск в фоне
│       ├── stop.sh           # Остановка
│       └── status.sh         # Проверка статуса
│
└── 📂 docs/                  # Документация
    ├── setup/                # Настройка и установка
    │   ├── QUICKSTART.md     # Быстрый старт
    │   ├── SETUP_GUIDE.md    # Подробная настройка
    │   ├── CHECKLIST.md      # Чеклист установки
    │   └── FAQ.md            # Часто задаваемые вопросы
    │
    ├── deployment/           # Развертывание на сервере
    │   ├── ULTRA_QUICK_GUIDE.md    # Ультра-быстрый гайд
    │   ├── README_SERVER.md        # Краткое руководство
    │   ├── DEPLOYMENT.md           # Полное руководство
    │   ├── DEPLOYMENT_DIAGRAM.md   # Визуальные схемы
    │   ├── UPLOAD_FROM_WINDOWS.md  # Загрузка с Windows
    │   └── CHEATSHEET.md           # Шпаргалка команд
    │
    └── development/          # Для разработчиков
        ├── DEVELOPERS.md     # API и расширение
        ├── CONTRIBUTING.md   # Вклад в проект
        └── PROJECT_SUMMARY.txt # Описание проекта
```

---

## 📖 Документация по категориям

### 🎯 Для начинающих
| Файл | Описание |
|------|----------|
| [START_HERE.md](START_HERE.md) | 👋 Начните отсюда |
| [docs/setup/QUICKSTART.md](docs/setup/QUICKSTART.md) | ⚡ Быстрый старт (5 минут) |
| [docs/setup/SETUP_GUIDE.md](docs/setup/SETUP_GUIDE.md) | 🔧 Подробная настройка |
| [docs/setup/CHECKLIST.md](docs/setup/CHECKLIST.md) | ✅ Чеклист установки |
| [docs/setup/FAQ.md](docs/setup/FAQ.md) | ❓ Частые вопросы |

### 🚀 Развертывание на сервере
| Файл | Описание |
|------|----------|
| [docs/deployment/ULTRA_QUICK_GUIDE.md](docs/deployment/ULTRA_QUICK_GUIDE.md) | ⚡ 2 минуты |
| [docs/deployment/README_SERVER.md](docs/deployment/README_SERVER.md) | 🚀 Быстрое руководство |
| [docs/deployment/DEPLOYMENT.md](docs/deployment/DEPLOYMENT.md) | 📖 Полное руководство |
| [docs/deployment/DEPLOYMENT_DIAGRAM.md](docs/deployment/DEPLOYMENT_DIAGRAM.md) | 🗺️ Визуальные схемы |
| [docs/deployment/UPLOAD_FROM_WINDOWS.md](docs/deployment/UPLOAD_FROM_WINDOWS.md) | 📤 Загрузка с Windows |
| [docs/deployment/CHEATSHEET.md](docs/deployment/CHEATSHEET.md) | 📋 Шпаргалка команд |

### 👨‍💻 Для разработчиков
| Файл | Описание |
|------|----------|
| [docs/development/DEVELOPERS.md](docs/development/DEVELOPERS.md) | 👨‍💻 API и расширение |
| [docs/development/CONTRIBUTING.md](docs/development/CONTRIBUTING.md) | 🤝 Вклад в проект |
| [docs/development/PROJECT_SUMMARY.txt](docs/development/PROJECT_SUMMARY.txt) | 📋 Описание проекта |

---

## 🎯 С чего начать?

### Я хочу установить бота локально
1. Прочитайте [docs/setup/QUICKSTART.md](docs/setup/QUICKSTART.md)
2. Следуйте [docs/setup/CHECKLIST.md](docs/setup/CHECKLIST.md)
3. При проблемах смотрите [docs/setup/FAQ.md](docs/setup/FAQ.md)

### Я хочу развернуть бота на сервере
1. Прочитайте [docs/deployment/ULTRA_QUICK_GUIDE.md](docs/deployment/ULTRA_QUICK_GUIDE.md) - самый быстрый вариант
2. Или [docs/deployment/DEPLOYMENT.md](docs/deployment/DEPLOYMENT.md) - полное руководство
3. Используйте [docs/deployment/CHEATSHEET.md](docs/deployment/CHEATSHEET.md) для быстрых команд

### Я хочу обновить бота на сервере
1. Используйте `scripts/linux/update.sh` для автоматического обновления
2. Или следуйте разделу "Обновление" в [docs/deployment/DEPLOYMENT.md](docs/deployment/DEPLOYMENT.md)
3. Быстрые команды в [docs/deployment/CHEATSHEET.md](docs/deployment/CHEATSHEET.md)

### Я хочу настроить 3x-ui
1. Откройте [docs/setup/SETUP_GUIDE.md](docs/setup/SETUP_GUIDE.md)
2. Следуйте разделу "Настройка 3x-ui"

### Я хочу модифицировать бота
1. Изучите [docs/development/DEVELOPERS.md](docs/development/DEVELOPERS.md)
2. Прочитайте [docs/development/CONTRIBUTING.md](docs/development/CONTRIBUTING.md)
3. Посмотрите примеры в DEVELOPERS.md

### У меня проблема
1. Проверьте [docs/setup/FAQ.md](docs/setup/FAQ.md)
2. Проверьте [docs/setup/CHECKLIST.md](docs/setup/CHECKLIST.md) - все ли настроено
3. Раздел "Устранение неполадок" в [docs/deployment/DEPLOYMENT.md](docs/deployment/DEPLOYMENT.md)
4. Изучите логи бота
5. Создайте Issue на GitHub

---

## ⚡ Быстрые ссылки

### Установка (локально)
```bash
# 1. Установка зависимостей
scripts\windows\install.bat  # Windows
pip install -r requirements.txt  # Linux

# 2. Настройка
copy .env.example .env  # Windows
cp .env.example .env    # Linux
# Отредактируйте .env файл

# 3. Запуск
scripts\windows\start.bat  # Windows
python src/bot.py          # Linux
```

### Развертывание на сервере
```bash
# Быстрое развертывание
cd ~/vpn-bot
scripts/linux/deploy.sh

# Обновление
scripts/linux/update.sh

# Управление
scripts/linux/status.sh
scripts/linux/stop.sh
```

---

## 🔧 Технологический стек

- **Python 3.8+**
- **python-telegram-bot** - Telegram Bot API
- **aiosqlite** - Асинхронная SQLite
- **requests** - HTTP запросы к 3x-ui API
- **qrcode** - Генерация QR кодов
- **python-dotenv** - Загрузка .env файлов

---

## 📊 Схема работы

```
Пользователь → Telegram Bot → Database (SQLite)
                      ↓
                   3x-ui API → VPN Server
                      ↓
                Конфигурация + QR код → Пользователь
```

Подробные схемы в [docs/deployment/DEPLOYMENT_DIAGRAM.md](docs/deployment/DEPLOYMENT_DIAGRAM.md)

---

## 🤝 Поддержка

- **Документация**: См. папку `docs/`
- **Issues**: GitHub Issues
- **Вклад**: См. [docs/development/CONTRIBUTING.md](docs/development/CONTRIBUTING.md)

---

## 📜 Лицензия

MIT License - см. [LICENSE](LICENSE)

---

**💡 Совет**: Файлы теперь организованы по папкам для удобной навигации!
- `start.sh` - Запуск бота
- `start_background.sh` - Запуск в фоновом режиме (screen)
- `stop.sh` - Остановка бота
- `status.sh` - Проверка статуса бота
- `update.sh` - 🔄 Обновление бота
- `backup.sh` - 💾 Резервное копирование

### Документация
- `README.md` - Основная документация
- `QUICKSTART.md` - Быстрый старт
- `SETUP_GUIDE.md` - Инструкция по настройке
- `DEPLOYMENT.md` - Развертывание на сервере (полное руководство)
- `README_SERVER.md` - Быстрое руководство для сервера
- `UPLOAD_FROM_WINDOWS.md` - Загрузка с Windows на сервер
- `CHEATSHEET.md` - Шпаргалка команд
- `CHECKLIST.md` - Чеклист установки
- `FAQ.md` - Часто задаваемые вопросы
- `DEVELOPERS.md` - Для разработчиков
- `CONTRIBUTING.md` - Для контрибьюторов
- `INDEX.md` - Навигация (этот файл)
- `LICENSE` - MIT лицензия

### Автоматически создаваемые файлы
- `vpn_users.db` - База данных SQLite (создается при первом запуске)
- `bot.log` - Логи бота (опционально)

## 🎯 С чего начать?

### Я хочу установить бота локально
1. Прочитайте [QUICKSTART.md](QUICKSTART.md)
2. Следуйте [CHECKLIST.md](CHECKLIST.md)
3. При проблемах смотрите [FAQ.md](FAQ.md)

### Я хочу развернуть бота на сервере
1. Прочитайте [DEPLOYMENT.md](DEPLOYMENT.md) - полное руководство
2. Используйте [CHEATSHEET.md](CHEATSHEET.md) для быстрых команд
3. Запустите `./deploy.sh` для автоматической установки

### Я хочу обновить бота на сервере
1. Используйте `./update.sh` для автоматического обновления
2. Или следуйте разделу "Обновление" в [DEPLOYMENT.md](DEPLOYMENT.md)
3. Быстрые команды в [CHEATSHEET.md](CHEATSHEET.md)

### Я хочу настроить 3x-ui
1. Откройте [SETUP_GUIDE.md](SETUP_GUIDE.md)
2. Следуйте разделу "Настройка 3x-ui"

### Я хочу модифицировать бота
1. Изучите [DEVELOPERS.md](DEVELOPERS.md)
2. Прочитайте [CONTRIBUTING.md](CONTRIBUTING.md)
3. Посмотрите примеры в DEVELOPERS.md

### У меня проблема
1. Проверьте [FAQ.md](FAQ.md)
2. Проверьте [CHECKLIST.md](CHECKLIST.md) - все ли настроено
3. Раздел "Устранение неполадок" в [DEPLOYMENT.md](DEPLOYMENT.md)
4. Изучите логи бота
5. Проверьте [CHECKLIST.md](CHECKLIST.md) - все ли настроено
3. Изучите логи бота
4. Создайте Issue на GitHub

## ⚡ Быстрые ссылки

### Установка
```bash
# 1. Установка зависимостей
pip install -r requirements.txt

# 2. Настройка
copy .env.example .env
# Отредактируйте .env файл

# 3. Запуск (Windows)
start.bat

# 3. Запуск (Linux)
chmod +x start.sh
./start.sh
```

### Основные команды бота
- `/start` - Главное меню
- `🚀 Создать VPN` - Создание нового VPN клиента
- `📊 Мой VPN` - Информация о VPN
- `🔄 Получить конфигурацию` - Повторная отправка конфигурации
- `ℹ️ Помощь` - Справка
- `👨‍💼 Админ панель` - Для администраторов

### Полезные команды управления

#### Windows
```batch
REM Установка
install.bat

REM Запуск
start.bat
```

#### Linux
```bash
# Запуск в фоне
./start_background.sh

# Проверка статуса
./status.sh

# Остановка
./stop.sh
```

## 🔧 Технологический стек

- **Python 3.8+**
- **python-telegram-bot** - Telegram Bot API
- **aiosqlite** - Асинхронная SQLite
- **requests** - HTTP запросы к 3x-ui API
- **qrcode** - Генерация QR кодов
- **python-dotenv** - Загрузка .env файлов

## 📊 Схема работы

```
Пользователь → Telegram Bot → Database
                      ↓
                   3x-ui API → VPN Server
                      ↓
                Конфигурация + QR код → Пользователь
```

## 🤝 Поддержка

- **Документация**: См. файлы выше
- **Issues**: GitHub Issues
- **Вклад**: См. [CONTRIBUTING.md](CONTRIBUTING.md)

## 📜 Лицензия

MIT License - см. [LICENSE](LICENSE)

---

**Совет**: Добавьте этот файл в закладки для быстрого доступа к документации!
