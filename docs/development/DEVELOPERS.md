# Документация для разработчиков

## Архитектура проекта

### Структура файлов

```
tg bot vpn/
├── bot.py              # Главный файл, обработчики команд и кнопок
├── xui_api.py          # Клиент для работы с 3x-ui API
├── database.py         # Работа с SQLite базой данных
├── config.py           # Загрузка конфигурации из .env
├── requirements.txt    # Python зависимости
└── vpn_users.db        # База данных (создается автоматически)
```

### Основные компоненты

#### 1. bot.py
- Telegram bot handlers (команды, кнопки)
- Логика взаимодействия с пользователем
- Интеграция с xui_api и database

#### 2. xui_api.py
- HTTP клиент для 3x-ui REST API
- Методы: login, add_client, get_inbound, get_client_stats
- Генерация конфигураций для клиентов

#### 3. database.py
- Асинхронная работа с SQLite через aiosqlite
- Таблицы: users, vpn_clients
- CRUD операции для пользователей и клиентов

#### 4. config.py
- Загрузка переменных окружения из .env
- Валидация обязательных параметров

## API Reference

### XUIClient (xui_api.py)

#### Инициализация
```python
from xui_api import XUIClient

client = XUIClient(
    host="https://your-server.com",
    port="54321",
    username="admin",
    password="password"
)
```

#### Методы

##### login() -> bool
Авторизация в панели 3x-ui.

```python
if client.login():
    print("Авторизация успешна")
```

##### add_client(email, inbound_id, traffic_limit_gb, expiry_days) -> Optional[Dict]
Создание нового VPN клиента.

```python
client_data = client.add_client(
    email="user_123",
    inbound_id=1,
    traffic_limit_gb=50,
    expiry_days=30
)

# Возвращает:
# {
#     'uuid': 'client-uuid',
#     'email': 'user_123',
#     'config': 'vmess://...',
#     'expiry_time': 1234567890,
#     'traffic_limit': 50
# }
```

##### get_inbound(inbound_id) -> Optional[Dict]
Получение информации о inbound.

```python
inbound = client.get_inbound(1)
print(inbound['protocol'])  # vmess, vless, etc.
```

##### get_client_stats(email) -> Optional[Dict]
Получение статистики клиента.

```python
stats = client.get_client_stats("user_123")
print(f"Upload: {stats['upload']} bytes")
print(f"Download: {stats['download']} bytes")
print(f"Total: {stats['total']} bytes")
```

### Database (database.py)

#### Инициализация
```python
from database import Database

db = Database("vpn_users.db")
await db.init_db()  # Создание таблиц
```

#### Методы

##### add_user(telegram_id, username, first_name, last_name) -> bool
Добавление пользователя.

```python
await db.add_user(
    telegram_id=123456789,
    username="john_doe",
    first_name="John",
    last_name="Doe"
)
```

##### get_user(telegram_id) -> Optional[Dict]
Получение пользователя.

```python
user = await db.get_user(123456789)
print(user['username'])
```

##### add_vpn_client(telegram_id, email, uuid, config, expiry_time, traffic_limit_gb) -> bool
Добавление VPN клиента.

```python
await db.add_vpn_client(
    telegram_id=123456789,
    email="user_123",
    uuid="client-uuid",
    config="vmess://...",
    expiry_time=1234567890,
    traffic_limit_gb=50
)
```

##### get_user_vpn_client(telegram_id) -> Optional[Dict]
Получение VPN клиента пользователя.

```python
vpn = await db.get_user_vpn_client(123456789)
print(vpn['config'])
```

##### get_all_active_clients() -> List[Dict]
Получение всех активных клиентов.

```python
clients = await db.get_all_active_clients()
for client in clients:
    print(f"{client['email']}: {client['username']}")
```

##### get_stats() -> Dict
Получение статистики.

```python
stats = await db.get_stats()
print(f"Total users: {stats['total_users']}")
print(f"Active clients: {stats['active_clients']}")
```

## Расширение функционала

### Добавление новой команды

```python
# bot.py

async def my_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /mycommand"""
    await update.message.reply_text("Hello from my command!")

# В функции main() добавить:
application.add_handler(CommandHandler("mycommand", my_command))
```

### Добавление новой кнопки

```python
# В функцию start_command или другое меню добавить кнопку:
keyboard.append([InlineKeyboardButton("Моя кнопка", callback_data="my_button")])

# В функцию button_callback добавить обработчик:
elif action == "my_button":
    await query.edit_message_text("Вы нажали мою кнопку!")
```

### Добавление уведомлений администратору

```python
async def notify_admin(bot, message: str):
    """Отправка уведомления администратору"""
    for admin_id in config.ADMIN_USER_IDS:
        try:
            await bot.send_message(chat_id=admin_id, text=message)
        except Exception as e:
            logger.error(f"Ошибка отправки уведомления админу {admin_id}: {e}")

# Использование:
await notify_admin(query.bot, "Новый пользователь создал VPN!")
```

### Добавление новой таблицы в БД

```python
# database.py

async def init_db(self):
    async with aiosqlite.connect(self.db_path) as db:
        # ... существующие таблицы ...
        
        await db.execute("""
            CREATE TABLE IF NOT EXISTS payments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id INTEGER,
                amount REAL,
                currency TEXT,
                status TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (telegram_id) REFERENCES users (telegram_id)
            )
        """)
        
        await db.commit()
```

### Интеграция с платежной системой

```python
# bot.py

from telegram import LabeledPrice

async def buy_vpn_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Покупка VPN через Telegram Payments"""
    chat_id = update.message.chat_id
    title = "VPN на 30 дней"
    description = "Доступ к VPN на 30 дней с лимитом 50GB"
    payload = "vpn_30days_50gb"
    currency = "RUB"
    price = 500  # 500 рублей
    prices = [LabeledPrice("VPN доступ", price * 100)]  # В копейках
    
    await context.bot.send_invoice(
        chat_id=chat_id,
        title=title,
        description=description,
        payload=payload,
        provider_token=config.PAYMENT_PROVIDER_TOKEN,
        currency=currency,
        prices=prices
    )

# Обработчик успешного платежа
async def successful_payment(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка успешного платежа"""
    payment = update.message.successful_payment
    user_id = update.effective_user.id
    
    # Создание VPN клиента после оплаты
    await create_vpn_for_user(update, user_id)
    
    await update.message.reply_text("Оплата прошла успешно! Создаю VPN...")
```

### Добавление реферальной системы

```python
# database.py - добавить таблицу
await db.execute("""
    CREATE TABLE IF NOT EXISTS referrals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        referrer_id INTEGER,
        referred_id INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        bonus_given INTEGER DEFAULT 0,
        FOREIGN KEY (referrer_id) REFERENCES users (telegram_id),
        FOREIGN KEY (referred_id) REFERENCES users (telegram_id)
    )
""")

# bot.py - обработка реферальной ссылки
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    
    # Проверка реферального кода
    if context.args and len(context.args) > 0:
        referrer_id = int(context.args[0])
        # Сохранить реферала в БД
        await db.add_referral(referrer_id, user.id)
        # Дать бонус рефереру
        await give_bonus(referrer_id, days=7)
```

### Логирование в файл

```python
# bot.py

import logging
from logging.handlers import RotatingFileHandler

# Настройка логирования
handler = RotatingFileHandler(
    'bot.log', 
    maxBytes=10*1024*1024,  # 10 MB
    backupCount=5
)
handler.setFormatter(logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
))
logger.addHandler(handler)
```

### Мультиязычность

```python
# translations.py

TRANSLATIONS = {
    'ru': {
        'welcome': 'Добро пожаловать!',
        'create_vpn': '🚀 Создать VPN',
        'my_vpn': '📊 Мой VPN'
    },
    'en': {
        'welcome': 'Welcome!',
        'create_vpn': '🚀 Create VPN',
        'my_vpn': '📊 My VPN'
    }
}

def t(key: str, lang: str = 'ru') -> str:
    """Перевод текста"""
    return TRANSLATIONS.get(lang, {}).get(key, key)

# Использование
await update.message.reply_text(t('welcome', user_lang))
```

### Кэширование с Redis

```python
import redis.asyncio as redis

# Инициализация
redis_client = redis.from_url("redis://localhost")

# Кэширование результатов
async def get_user_cache(user_id: int):
    key = f"user:{user_id}"
    cached = await redis_client.get(key)
    if cached:
        return json.loads(cached)
    
    user = await db.get_user(user_id)
    await redis_client.setex(key, 3600, json.dumps(user))  # TTL 1 час
    return user
```

### Периодические задачи

```python
from telegram.ext import JobQueue
import asyncio

async def check_expired_vpn(context: ContextTypes.DEFAULT_TYPE):
    """Проверка истекших VPN и уведомление пользователей"""
    clients = await db.get_all_active_clients()
    now = int(datetime.now().timestamp() * 1000)
    
    for client in clients:
        if client['expiry_time'] < now:
            # Деактивировать клиента
            await db.deactivate_vpn_client(client['email'])
            
            # Уведомить пользователя
            await context.bot.send_message(
                chat_id=client['telegram_id'],
                text="⚠️ Срок действия вашего VPN истек!"
            )

# В функции main()
job_queue = application.job_queue
job_queue.run_repeating(check_expired_vpn, interval=3600)  # Каждый час
```

## API Endpoints 3x-ui

### Авторизация
```
POST /login
Body: username=admin&password=password
```

### Получение всех Inbounds
```
GET /panel/api/inbounds/list
```

### Получение Inbound по ID
```
GET /panel/api/inbounds/get/{id}
```

### Обновление Inbound (добавление клиента)
```
POST /panel/api/inbounds/update/{id}
Body: JSON с настройками inbound
```

### Статистика клиента
```
GET /panel/api/inbounds/getClientTraffics/{email}
```

### Сброс статистики клиента
```
POST /panel/api/inbounds/resetClientTraffic/{email}
```

## Тестирование

### Юнит-тесты

```python
# test_xui_api.py

import pytest
from xui_api import XUIClient

@pytest.mark.asyncio
async def test_login():
    client = XUIClient("http://localhost", "54321", "admin", "admin")
    result = client.login()
    assert result == True

@pytest.mark.asyncio
async def test_add_client():
    client = XUIClient("http://localhost", "54321", "admin", "admin")
    client.login()
    
    client_data = client.add_client("test@example.com", 1, 50, 30)
    assert client_data is not None
    assert 'uuid' in client_data
```

### Запуск тестов
```bash
pip install pytest pytest-asyncio
pytest
```

## Деплой

### Docker

```dockerfile
# Dockerfile

FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "bot.py"]
```

```yaml
# docker-compose.yml

version: '3.8'

services:
  vpn_bot:
    build: .
    restart: always
    volumes:
      - ./vpn_users.db:/app/vpn_users.db
      - ./.env:/app/.env
    environment:
      - TZ=Europe/Moscow
```

### Мониторинг

```python
# monitoring.py

import psutil
import time

async def system_stats():
    """Получение системной статистики"""
    return {
        'cpu': psutil.cpu_percent(),
        'memory': psutil.virtual_memory().percent,
        'disk': psutil.disk_usage('/').percent
    }

# Периодическая отправка админу
async def send_stats_to_admin(context: ContextTypes.DEFAULT_TYPE):
    stats = await system_stats()
    message = f"""
📊 Системная статистика:
CPU: {stats['cpu']}%
RAM: {stats['memory']}%
Disk: {stats['disk']}%
"""
    for admin_id in config.ADMIN_USER_IDS:
        await context.bot.send_message(admin_id, message)
```

## Лучшие практики

1. **Обработка ошибок**: Всегда оборачивайте критичные операции в try-except
2. **Логирование**: Логируйте все важные события
3. **Валидация**: Проверяйте входные данные от пользователей
4. **Безопасность**: Никогда не показывайте внутренние ошибки пользователям
5. **Резервные копии**: Регулярно делайте бэкап базы данных
6. **Мониторинг**: Следите за работой бота и сервера
7. **Документирование**: Комментируйте сложный код

## Полезные ссылки

- [python-telegram-bot документация](https://docs.python-telegram-bot.org/)
- [3x-ui GitHub](https://github.com/MHSanaei/3x-ui)
- [aiosqlite документация](https://aiosqlite.omnilib.dev/)
