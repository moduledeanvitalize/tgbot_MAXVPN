# Инструкция по настройке 3x-ui и получению данных

## 1. Создание Telegram бота

1. Откройте Telegram и найдите [@BotFather](https://t.me/BotFather)
2. Отправьте команду `/newbot`
3. Придумайте имя для бота (например: "My VPN Bot")
4. Придумайте username для бота (должен заканчиваться на bot, например: "myvpn_bot")
5. Скопируйте токен, который выдаст BotFather - это ваш `TELEGRAM_BOT_TOKEN`

Пример токена: `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`

## 2. Получение вашего Telegram ID

1. Найдите в Telegram бота [@userinfobot](https://t.me/userinfobot)
2. Отправьте любое сообщение
3. Бот вернет ваш ID - это ваш `ADMIN_USER_IDS`

Пример: `123456789`

Если администраторов несколько, перечислите через запятую: `123456789,987654321`

## 3. Установка 3x-ui (если еще не установлена)

### Автоматическая установка:

```bash
bash <(curl -Ls https://raw.githubusercontent.com/mhsanaei/3x-ui/master/install.sh)
```

### После установки:

1. Откройте панель: `http://ваш-ip:54321`
2. Войдите с логином и паролем (по умолчанию: admin/admin)
3. **ОБЯЗАТЕЛЬНО смените пароль!**

## 4. Настройка Inbound в 3x-ui

1. Откройте панель 3x-ui
2. Перейдите на вкладку "Inbounds"
3. Нажмите "+ Add Inbound"
4. Заполните параметры:

### Рекомендуемые настройки:

**Общие:**
- Remark (имя): `VPN Bot`
- Protocol: `vmess` или `vless`
- Port: любой свободный порт (например, 443 или 10086)
- Network: `ws` (WebSocket)
- Enable TLS: включите, если есть домен с SSL сертификатом

**Настройки клиента (Settings):**
- Можно оставить пустым - бот будет добавлять клиентов автоматически

5. Нажмите "Add" или "Save"
6. Запомните ID этого Inbound (первая колонка в таблице) - это ваш `INBOUND_ID`

### Пример конфигурации Inbound:

```json
{
  "remark": "VPN Bot",
  "enable": true,
  "protocol": "vmess",
  "port": 10086,
  "settings": {
    "clients": [],
    "disableInsecureEncryption": false
  },
  "streamSettings": {
    "network": "ws",
    "security": "none",
    "wsSettings": {
      "path": "/vpn",
      "headers": {}
    }
  }
}
```

## 5. Получение данных для .env

После выполнения всех шагов у вас должны быть:

```env
# Из шага 1
TELEGRAM_BOT_TOKEN=токен_от_BotFather

# Из шага 2
ADMIN_USER_IDS=ваш_id

# Адрес вашего сервера
XUI_HOST=http://ваш-ip-адрес
# или с доменом:
XUI_HOST=https://ваш-домен.com

# Порт панели 3x-ui (по умолчанию 54321)
XUI_PORT=54321

# Логин и пароль от панели 3x-ui
XUI_USERNAME=admin
XUI_PASSWORD=ваш_новый_пароль

# ID Inbound из шага 4
INBOUND_ID=1

# Настройки по умолчанию для новых пользователей
TRAFFIC_LIMIT_GB=50      # Лимит трафика в GB
EXPIRY_DAYS=30           # Срок действия в днях
```

## 6. Проверка настроек

### Проверка доступности панели:

```bash
curl http://ваш-ip:54321/login
```

Должен вернуть JSON с полем success.

### Проверка Telegram бота:

1. Найдите своего бота по username
2. Отправьте `/start`
3. Если бот отвечает - всё настроено правильно!

## 7. Безопасность

### Обязательно:

1. **Смените пароль панели 3x-ui**
   - Зайдите в панель
   - Settings → Users → Change Password

2. **Ограничьте доступ к панели по IP** (рекомендуется)
   - В настройках панели укажите только разрешенные IP
   - Или используйте firewall:
   ```bash
   ufw allow from ваш-ip to any port 54321
   ```

3. **Используйте HTTPS для панели**
   - Получите SSL сертификат (Let's Encrypt)
   - Настройте в панели 3x-ui

4. **Регулярно обновляйте 3x-ui:**
   ```bash
   bash <(curl -Ls https://raw.githubusercontent.com/mhsanaei/3x-ui/master/install.sh)
   ```

## 8. Тестирование

После настройки всего выполните:

1. Убедитесь, что файл `.env` заполнен
2. Установите зависимости: `pip install -r requirements.txt`
3. Запустите бота: `python src/bot.py` или `scripts\windows\start.bat`
4. Найдите бота в Telegram и отправьте `/start`
5. Создайте тестового VPN пользователя
6. Проверьте, что конфигурация работает

## Полезные команды 3x-ui

```bash
# Статус сервиса
systemctl status x-ui

# Перезапуск
systemctl restart x-ui

# Логи
journalctl -u x-ui -f

# Обновление
bash <(curl -Ls https://raw.githubusercontent.com/mhsanaei/3x-ui/master/install.sh)
```

## Поддержка

Если возникли проблемы:
1. Проверьте логи бота
2. Проверьте доступность панели 3x-ui
3. Убедитесь, что все данные в .env правильные
4. Проверьте, что Inbound активен и настроен правильно
