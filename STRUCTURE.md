# 📁 Новая структура проекта

## ✅ Что изменилось

Все файлы теперь организованы по логическим папкам для удобной навигации!

---

## 📂 Текущая структура

```
tg-bot-vpn/
│
├── 📄 README.md              # Главная документация
├── 📄 START_HERE.md          # 👋 Начните отсюда!
├── 📄 INDEX.md               # 🗺️ Полная карта проекта
├── 📄 requirements.txt       # Python зависимости
├── 📄 .env.example           # Пример конфигурации
├── 📄 LICENSE                # MIT лицензия
│
├── 📂 src/                   # 💻 Исходный код
│   ├── README.md             # Описание исходников
│   ├── bot.py                # Главный файл бота
│   ├── config.py             # Конфигурация
│   ├── database.py           # Работа с БД
│   └── xui_api.py            # API клиент для 3x-ui
│
├── 📂 scripts/               # 🔧 Скрипты управления
│   ├── README.md             # Описание скриптов
│   │
│   ├── 📂 windows/           # Скрипты для Windows
│   │   ├── install.bat       # Установка зависимостей
│   │   ├── start.bat         # Запуск бота
│   │   ├── stop.bat          # Остановка
│   │   └── upload_to_server.bat  # Загрузка на сервер
│   │
│   └── 📂 linux/             # Скрипты для Linux
│       ├── install_server.sh # Полная установка
│       ├── deploy.sh         # Развертывание
│       ├── update.sh         # Обновление
│       ├── backup.sh         # Резервная копия
│       ├── start.sh          # Запуск
│       ├── start_background.sh # Запуск в фоне
│       ├── stop.sh           # Остановка
│       └── status.sh         # Статус
│
└── 📂 docs/                  # 📚 Документация
    ├── README.md             # Центр документации
    │
    ├── 📂 setup/             # Настройка и установка
    │   ├── README.md         # Навигация по разделу
    │   ├── QUICKSTART.md     # ⚡ Быстрый старт (5 мин)
    │   ├── SETUP_GUIDE.md    # 🔧 Подробная настройка
    │   ├── CHECKLIST.md      # ✅ Чеклист
    │   └── FAQ.md            # ❓ Частые вопросы
    │
    ├── 📂 deployment/        # Развертывание
    │   ├── README.md         # Навигация по разделу
    │   ├── ULTRA_QUICK_GUIDE.md    # ⚡ 2 минуты
    │   ├── README_SERVER.md        # 🚀 Краткое руководство
    │   ├── DEPLOYMENT.md           # 📖 Полное руководство
    │   ├── DEPLOYMENT_DIAGRAM.md   # 🗺️ Схемы
    │   ├── UPLOAD_FROM_WINDOWS.md  # 📤 Загрузка с Windows
    │   └── CHEATSHEET.md           # 📋 Шпаргалка
    │
    └── 📂 development/       # Для разработчиков
        ├── README.md         # Навигация по разделу
        ├── DEVELOPERS.md     # 👨‍💻 API и архитектура
        ├── CONTRIBUTING.md   # 🤝 Вклад в проект
        └── PROJECT_SUMMARY.txt # 📋 Описание проекта
```

---

## 🎯 Быстрая навигация

### Я новичок, с чего начать?
→ [START_HERE.md](START_HERE.md) → [docs/setup/QUICKSTART.md](docs/setup/QUICKSTART.md)

### Хочу развернуть на сервере
→ [docs/deployment/ULTRA_QUICK_GUIDE.md](docs/deployment/ULTRA_QUICK_GUIDE.md)

### Нужна полная карта проекта
→ [INDEX.md](INDEX.md)

### Ищу конкретный документ
→ [docs/README.md](docs/README.md) - центр документации

### Хочу посмотреть код
→ [src/README.md](src/README.md) - описание исходников

### Нужны скрипты
→ [scripts/README.md](scripts/README.md) - все скрипты

---

## 💡 Преимущества новой структуры

✅ **Логичная организация** - файлы разделены по назначению  
✅ **Легкая навигация** - README в каждой папке  
✅ **Масштабируемость** - легко добавлять новые документы  
✅ **Чистота** - корневая директория не захламлена  
✅ **Профессионализм** - стандартная структура проекта  

---

## 📚 Документация теперь в docs/

### 🎯 [docs/setup/](docs/setup/)
Всё для начальной настройки и локального запуска

### 🚀 [docs/deployment/](docs/deployment/)
Всё для развертывания на production сервере

### 👨‍💻 [docs/development/](docs/development/)
Всё для разработчиков и контрибьюторов

---

## 🔧 Скрипты теперь в scripts/

### 🪟 [scripts/windows/](scripts/windows/)
Bat-файлы для Windows пользователей

### 🐧 [scripts/linux/](scripts/linux/)
Shell-скрипты для Linux серверов

---

## 💻 Код теперь в src/

### [src/](src/)
Весь Python код в одной папке

---

## 🗺️ Как использовать новую структуру

### Запуск бота:
```bash
# Windows
scripts\windows\start.bat

# Linux  
python src/bot.py
# или на сервере systemd автоматически запускает
```

### Чтение документации:
1. Откройте [docs/README.md](docs/README.md)
2. Выберите нужный раздел
3. Читайте README раздела для навигации
4. Выбирайте конкретный документ

### Использование скриптов:
1. Откройте [scripts/README.md](scripts/README.md)
2. Выберите вашу ОС (windows/linux)
3. Используйте нужный скрипт

---

## 📝 Обновленные пути

### В коде (если нужно запускать напрямую):

**Было:**
```bash
python bot.py
```

**Стало:**
```bash
python src/bot.py
```

### В скриптах:

Скрипты обновлены и автоматически используют правильные пути!

---

## 🔗 Главные файлы в корне

В корне остались только самые важные файлы:

- **README.md** - главная документация с обзором
- **START_HERE.md** - точка входа для новичков
- **INDEX.md** - полная карта проекта
- **requirements.txt** - зависимости Python
- **.env.example** - пример конфигурации
- **LICENSE** - лицензия проекта

---

## ✨ Что делать дальше?

1. **Ознакомьтесь с новой структурой**: [INDEX.md](INDEX.md)
2. **Начните работу**: [START_HERE.md](START_HERE.md)
3. **Изучите документацию**: [docs/README.md](docs/README.md)

---

**Приятной работы с улучшенной структурой! 🎉**
