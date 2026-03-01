# 📂 Скрипты / Scripts

Эта папка содержит скрипты для управления ботом на разных платформах.

## 📁 Структура

```
scripts/
├── windows/          # Скрипты для Windows
└── linux/            # Скрипты для Linux
```

## 🪟 Windows

**Расположение:** [windows/](windows/)

| Скрипт | Описание |
|--------|----------|
| `install.bat` | Установка Python зависимостей |
| `start.bat` | Запуск бота |
| `stop.bat` | Остановка бота |
| `upload_to_server.bat` | Автоматическая загрузка файлов на сервер |

### Использование:
```batch
REM Установка
scripts\windows\install.bat

REM Запуск
scripts\windows\start.bat

REM Загрузка на сервер
scripts\windows\upload_to_server.bat
```

---

## 🐧 Linux

**Расположение:** [linux/](linux/)

| Скрипт | Описание |
|--------|----------|
| `install_server.sh` | Полная автоматическая установка на сервер |
| `deploy.sh` | Первоначальное развертывание |
| `update.sh` | Обновление бота |
| `backup.sh` | Резервное копирование базы данных |
| `start.sh` | Запуск бота |
| `start_background.sh` | Запуск в фоновом режиме (screen) |
| `stop.sh` | Остановка бота |
| `status.sh` | Проверка статуса |

### Использование:
```bash
# Развертывание
cd ~/vpn-bot
chmod +x scripts/linux/*.sh
scripts/linux/deploy.sh

# Обновление
scripts/linux/update.sh

# Управление
scripts/linux/status.sh
scripts/linux/stop.sh
scripts/linux/start.sh

# Резервная копия
scripts/linux/backup.sh
```

---

## 📚 Документация

- **Для Windows:** См. [docs/deployment/UPLOAD_FROM_WINDOWS.md](../docs/deployment/UPLOAD_FROM_WINDOWS.md)
- **Для Linux:** См. [docs/deployment/DEPLOYMENT.md](../docs/deployment/DEPLOYMENT.md)
- **Быстрый старт:** См. [docs/deployment/ULTRA_QUICK_GUIDE.md](../docs/deployment/ULTRA_QUICK_GUIDE.md)

## 🔙 Назад

[← Вернуться к главной документации](../README.md)
