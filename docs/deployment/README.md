# 🚀 Развертывание на сервере / Deployment

Документация для переноса VPN Telegram бота на production сервер и его обслуживания.

---

## 📄 Документы

| Файл | Время | Описание |
|------|--------|----------|
| **[ULTRA_QUICK_GUIDE.md](ULTRA_QUICK_GUIDE.md)** | 2 мин | ⚡ Для опытных - минимум команд |
| **[README_SERVER.md](README_SERVER.md)** | 5 мин | 🚀 Краткое руководство с основными шагами |
| **[DEPLOYMENT.md](DEPLOYMENT.md)** | 30 мин | 📖 Полное руководство со всеми деталями |
| **[DEPLOYMENT_DIAGRAM.md](DEPLOYMENT_DIAGRAM.md)** | 5 мин | 🗺️ Визуальные схемы и диаграммы |
| **[UPLOAD_FROM_WINDOWS.md](UPLOAD_FROM_WINDOWS.md)** | 10 мин | 📤 Методы загрузки файлов с Windows |
| **[CHEATSHEET.md](CHEATSHEET.md)** | - | 📋 Шпаргалка команд для быстрого доступа |

---

## 🎯 Выберите ваш уровень

### ⚡ Опытный пользователь (2 минуты)
→ **[ULTRA_QUICK_GUIDE.md](ULTRA_QUICK_GUIDE.md)**

Готовые команды copy-paste для быстрого развертывания.

### 🚀 Базовый уровень (5-10 минут)
→ **[README_SERVER.md](README_SERVER.md)**

Краткое руководство с основными шагами без лишних деталей.

### 📖 Детальное изучение (30+ минут)
→ **[DEPLOYMENT.md](DEPLOYMENT.md)**

Полное руководство с объяснениями, вариантами и troubleshooting.

### 🗺️ Визуальное понимание
→ **[DEPLOYMENT_DIAGRAM.md](DEPLOYMENT_DIAGRAM.md)**

Схемы процессов, архитектуры и структуры файлов.

---

## 📚 Содержание документов

### ULTRA_QUICK_GUIDE.md
- Copy-paste команды для развертывания
- Минимальный .env
- Команды обновления
- Основные команды управления
- Частые ошибки (таблица)

### README_SERVER.md
- TL;DR развертывание
- Загрузка файлов (Windows → Linux)
- Настройка .env
- Обновление
- Устранение проблем
- Полезные алиасы

### DEPLOYMENT.md (7 разделов)
1. Подготовка сервера
2. Установка бота
3. Запуск бота (systemd, screen, nohup)
4. Обновление бота
5. Мониторинг и логи
6. Резервное копирование
7. Устранение неполадок

### DEPLOYMENT_DIAGRAM.md
- Процесс развертывания (схема)
- Процесс обновления (схема)
- Архитектура системы
- Структура файлов на сервере
- Цикл жизни обновления

### UPLOAD_FROM_WINDOWS.md
- Необходимые инструменты
- Метод 1: Git Bash + rsync
- Метод 2: Git Bash + scp
- Метод 3: WinSCP (GUI)
- Метод 4: PowerShell + OpenSSH
- Настройка SSH ключей
- Bat-файл для автоматизации

### CHEATSHEET.md
- Быстрое развертывание
- Управление ботом (systemd/screen)
- Обновление (3 способа)
- Резервное копирование
- Мониторинг
- Устранение проблем
- Полезные алиасы

---

## 🛤️ Рекомендуемый путь

### Первое развертывание:
1. **Windows:** [UPLOAD_FROM_WINDOWS.md](UPLOAD_FROM_WINDOWS.md) - загрузите файлы
2. **Сервер:** [DEPLOYMENT.md](DEPLOYMENT.md) - следуйте шагам
3. **Проверка:** [README_SERVER.md](README_SERVER.md) - проверьте статус

### Обновление:
1. [CHEATSHEET.md](CHEATSHEET.md) - найдите нужную команду
2. Выполните обновление
3. Проверьте логи

### Проблемы:
1. [CHEATSHEET.md](CHEATSHEET.md) - частые ошибки
2. [DEPLOYMENT.md](DEPLOYMENT.md) - раздел 7 (Устранение неполадок)
3. [FAQ.md](../setup/FAQ.md) - общие вопросы

---

## 🎯 Какой документ мне нужен?

| Ситуация | Документ |
|----------|----------|
| Первый раз развертываю | [README_SERVER.md](README_SERVER.md) или [DEPLOYMENT.md](DEPLOYMENT.md) |
| Нужно очень быстро | [ULTRA_QUICK_GUIDE.md](ULTRA_QUICK_GUIDE.md) |
| Не знаю как загрузить с Windows | [UPLOAD_FROM_WINDOWS.md](UPLOAD_FROM_WINDOWS.md) |
| Нужна схема процесса | [DEPLOYMENT_DIAGRAM.md](DEPLOYMENT_DIAGRAM.md) |
| Забыл команду | [CHEATSHEET.md](CHEATSHEET.md) |
| Обновляю бота | [CHEATSHEET.md](CHEATSHEET.md) раздел "Обновление" |
| Настраиваю systemd | [DEPLOYMENT.md](DEPLOYMENT.md) раздел 3 |
| Проблемы на сервере | [DEPLOYMENT.md](DEPLOYMENT.md) раздел 7 |

---

## 🔧 Связанные документы

- **Перед развертыванием:** [../setup/SETUP_GUIDE.md](../setup/SETUP_GUIDE.md)
- **После развертывания:** [CHEATSHEET.md](CHEATSHEET.md)
- **Для разработки:** [../development/DEVELOPERS.md](../development/DEVELOPERS.md)

---

## 🔙 Навигация

- [← К категориям документации](../)
- [← Главная документация](../../README.md)
- [← Полная карта проекта](../../INDEX.md)

---

**Успешного развертывания! 🚀**
