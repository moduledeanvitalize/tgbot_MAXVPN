# 🚀 Начните здесь!

## Добро пожаловать в VPN Telegram Bot для 3x-ui

Этот проект создан для автоматического управления VPN клиентами через Telegram бота.

> **💡 Новое:** Проект теперь организован по папкам! См. [STRUCTURE.md](STRUCTURE.md) для описания.

---

## ⚡ Что дальше?

### Вариант 1: Развертывание на сервере (РЕКОМЕНДУЕТСЯ)
👉 **[docs/deployment/ULTRA_QUICK_GUIDE.md](docs/deployment/ULTRA_QUICK_GUIDE.md)** - Ультра-быстрый гайд (2 минуты)  
👉 **[docs/deployment/README_SERVER.md](docs/deployment/README_SERVER.md)** - Быстрое руководство для сервера  
👉 **[docs/deployment/DEPLOYMENT.md](docs/deployment/DEPLOYMENT.md)** - Полное руководство по развертыванию  
👉 **[docs/deployment/UPLOAD_FROM_WINDOWS.md](docs/deployment/UPLOAD_FROM_WINDOWS.md)** - Загрузка с Windows  

### Вариант 2: Локальный запуск (тестирование)
👉 **[docs/setup/QUICKSTART.md](docs/setup/QUICKSTART.md)** - Быстрый старт (5 минут)  
👉 **[docs/setup/SETUP_GUIDE.md](docs/setup/SETUP_GUIDE.md)** - Подробная настройка  

### Вариант 3: Навигация по всей документации
👉 **[INDEX.md](INDEX.md)** - Полная карта проекта

---

## 📦 Что уже создано?

✅ Полностью рабочий Telegram бот  
✅ Интеграция с 3x-ui API  
✅ База данных для хранения пользователей  
✅ Генерация QR кодов  
✅ Админ панель  
✅ Полная документация  
✅ Скрипты для запуска  

---

## 🎯 Три простых шага:

### 1️⃣ Установите зависимости
```bash
# Windows
scripts\windows\install.bat

# Linux
pip install -r requirements.txt
```

### 2️⃣ Настройте конфигурацию
```bash
# Скопируйте пример
copy .env.example .env   (Windows)
cp .env.example .env     (Linux)

# Откройте .env и заполните:
# - TELEGRAM_BOT_TOKEN (получите у @BotFather)
# - ADMIN_USER_IDS (ваш ID от @userinfobot)
# - XUI_HOST (адрес вашего сервера 3x-ui)
# - XUI_USERNAME и XUI_PASSWORD (от панели 3x-ui)
# - INBOUND_ID (ID inbound из панели 3x-ui)
```

### 3️⃣ Запустите бота
```bash
# Windows
start.bat

# Linux
chmod +x start.sh
./start.sh
```

---

## 📚 Документация

### Для начинающих
| Файл | Описание |
|------|----------|
| **[INDEX.md](INDEX.md)** | 🗺️ Навигация по всей документации |
| **[QUICKSTART.md](QUICKSTART.md)** | ⚡ Быстрый старт за 5 минут |
| **[SETUP_GUIDE.md](SETUP_GUIDE.md)** | 🔧 Подробная инструкция по настройке |
| **[CHECKLIST.md](CHECKLIST.md)** | ✅ Чеклист для проверки установки |
| **[FAQ.md](FAQ.md)** | ❓ Часто задаваемые вопросы |

### Для развертывания на сервере
| Файл | Описание |
|------|----------|
| **[ULTRA_QUICK_GUIDE.md](ULTRA_QUICK_GUIDE.md)** | ⚡ Ультра-быстрый гайд (2 минуты) |
| **[README_SERVER.md](README_SERVER.md)** | 🚀 Быстрое руководство для сервера |
| **[DEPLOYMENT.md](DEPLOYMENT.md)** | 📖 Полное руководство по развертыванию |
| **[DEPLOYMENT_DIAGRAM.md](DEPLOYMENT_DIAGRAM.md)** | 🗺️ Визуальные схемы процесса |
| **[UPLOAD_FROM_WINDOWS.md](UPLOAD_FROM_WINDOWS.md)** | 📤 Загрузка с Windows на сервер |
| **[CHEATSHEET.md](CHEATSHEET.md)** | 📋 Шпаргалка команд |

### Для разработчиков
| Файл | Описание |
|------|----------|
| **[DEVELOPERS.md](DEVELOPERS.md)** | 👨‍💻 API и расширение функционала |
| **[CONTRIBUTING.md](CONTRIBUTING.md)** | 🤝 Как внести свой вклад |
| **[PROJECT_SUMMARY.txt](PROJECT_SUMMARY.txt)** | 📋 Краткое описание проекта |

---

## ❓ Проблемы?

1. ✅ Используйте **[CHECKLIST.md](CHECKLIST.md)** для проверки всех шагов
2. 📖 Смотрите **[FAQ.md](FAQ.md)** для решения типичных проблем
3. 🔍 Проверьте логи бота на наличие ошибок

---

## 🎉 Готово!

После настройки:
1. Найдите своего бота в Telegram
2. Отправьте `/start`
3. Нажмите "🚀 Создать VPN"
4. Получите конфигурацию!

---

**💡 Совет**: Начните с INDEX.md для полной навигации по проекту!

---

© 2026 VPN Telegram Bot | MIT License
