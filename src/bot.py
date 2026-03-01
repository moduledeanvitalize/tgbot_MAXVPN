"""
VPN Telegram Bot for 3x-ui
Автоматическое создание VPN клиентов для пользователей
"""
import logging
import asyncio
from datetime import datetime, timedelta
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, 
    CommandHandler, 
    CallbackQueryHandler, 
    ContextTypes,
    MessageHandler,
    filters
)

import config
from xui_api import XUIClient
from database import Database

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Инициализация
db = Database(config.DATABASE_PATH)
xui_client = XUIClient(
    config.XUI_HOST,
    config.XUI_PORT,
    config.XUI_USERNAME,
    config.XUI_PASSWORD
)


def is_admin(user_id: int) -> bool:
    """Проверка, является ли пользователь администратором"""
    return user_id in config.ADMIN_USER_IDS


def build_client_label(user) -> str:
    """Сформировать имя клиента на основе Telegram username"""
    if user.username:
        base = f"@{user.username}"
    else:
        base = f"user_{user.id}"
    # Добавляем суффикс для уникальности в БД
    return f"{base}_{int(datetime.now().timestamp())}"


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start"""
    user = update.effective_user
    
    # Сохранение пользователя в БД
    await db.add_user(
        telegram_id=user.id,
        username=user.username,
        first_name=user.first_name,
        last_name=user.last_name
    )
    
    # Проверка наличия VPN клиента
    vpn_client = await db.get_user_vpn_client(user.id)
    
    keyboard = []
    
    if vpn_client:
        keyboard.append([InlineKeyboardButton("📊 Мой VPN", callback_data="my_vpn")])
        keyboard.append([InlineKeyboardButton("🔄 Получить конфигурацию", callback_data="get_config")])
        keyboard.append([InlineKeyboardButton("🔄 Пересоздать VPN", callback_data="recreate_vpn")])
    else:
        keyboard.append([InlineKeyboardButton("🚀 Создать VPN", callback_data="create_vpn")])
    
    keyboard.append([InlineKeyboardButton("ℹ️ Помощь", callback_data="help")])
    
    if is_admin(user.id):
        keyboard.append([InlineKeyboardButton("👨‍💼 Админ панель", callback_data="admin_panel")])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    welcome_text = f"""
👋 Добро пожаловать, {user.first_name}!

Это бот для автоматического создания VPN конфигураций.

Выберите действие из меню ниже:
"""
    
    await update.message.reply_text(welcome_text, reply_markup=reply_markup)


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик нажатий на кнопки"""
    query = update.callback_query
    await query.answer()
    
    user_id = query.from_user.id
    action = query.data
    
    if action == "create_vpn":
        await create_vpn_for_user(query, user_id, context)
    
    elif action == "recreate_vpn":
        await recreate_vpn_for_user(query, user_id, context)
    
    elif action == "my_vpn":
        await show_my_vpn(query, user_id)
    
    elif action == "get_config":
        await send_config(query, user_id, context)
    
    elif action == "help":
        await show_help(query)
    
    elif action == "admin_panel":
        if is_admin(user_id):
            await show_admin_panel(query)
        else:
            await query.edit_message_text("❌ У вас нет прав администратора")
    
    elif action == "admin_stats":
        if is_admin(user_id):
            await show_stats(query)
    
    elif action == "admin_users":
        if is_admin(user_id):
            await show_all_users(query)
    elif action == "admin_set_expiry":
        if is_admin(user_id):
            context.user_data['admin_action'] = 'set_expiry'
            await show_all_users(query, context)
    elif action == "admin_set_traffic":
        if is_admin(user_id):
            context.user_data['admin_action'] = 'set_traffic'
            await show_all_users(query, context)
    
    elif action == "back_to_main":
        await back_to_main_menu(query, user_id)


async def create_vpn_for_user(query, user_id: int, context: ContextTypes.DEFAULT_TYPE):
    """Создание VPN клиента для пользователя"""
    try:
        await query.edit_message_text("⏳ Создаю VPN конфигурацию, пожалуйста подождите...")
        
        # Проверка, есть ли уже активный клиент
        existing_client = await db.get_user_vpn_client(user_id)
        if existing_client:
            # Проверяем, является ли это старой конфигурацией (vmess://) или subscription URL
            if existing_client['config'].startswith(('vmess://', 'vless://', 'trojan://')):
                # Старая конфигурация - предложим пересоздать
                keyboard = [
                    [InlineKeyboardButton("🔄 Пересоздать VPN", callback_data="recreate_vpn")],
                    [InlineKeyboardButton("🔙 Главное меню", callback_data="back_to_main")]
                ]
                reply_markup = InlineKeyboardMarkup(keyboard)
                await query.edit_message_text(
                    "⚠️ У вас старая конфигурация VPN!\n"
                    "Нажмите 'Пересоздать VPN' для получения ссылки на подписку.",
                    reply_markup=reply_markup
                )
                return
            else:
                # Уже есть подписка
                await query.edit_message_text(
                    "❌ У вас уже есть активный VPN клиент!\n"
                    "Используйте кнопку '🔗 Получить подписку' для получения ссылки."
                )
                return
        
        # Генерация email для клиента
        email = build_client_label(query.from_user)
        
        # Авторизация в 3x-ui
        if not xui_client.session_cookie:
            if not xui_client.login():
                await query.edit_message_text(
                    "❌ Ошибка подключения к VPN серверу.\n"
                    "Пожалуйста, попробуйте позже или свяжитесь с администратором."
                )
                return
        
        # Создание клиента
        client_data = xui_client.add_client(
            email=email,
            inbound_id=config.INBOUND_ID,
            traffic_limit_gb=config.TRAFFIC_LIMIT_GB,
            expiry_days=config.EXPIRY_DAYS
        )
        
        if not client_data:
            await query.edit_message_text(
                "❌ Ошибка создания VPN клиента.\n"
                "Пожалуйста, попробуйте позже или свяжитесь с администратором."
            )
            return
        
        # Сохранение в БД
        await db.add_vpn_client(
            telegram_id=user_id,
            email=email,
            uuid=client_data['uuid'],
            config=client_data['subscription_url'],
            expiry_time=client_data['expiry_time'],
            traffic_limit_gb=client_data['traffic_limit_gb']
        )
        
        # Отправка ссылки на подписку
        subscription_url = client_data['subscription_url']
        expiry_date = datetime.fromtimestamp(client_data['expiry_time'] / 1000)
        
        message = f"""
✅ VPN успешно создан!

📊 Параметры:
• Лимит трафика: {client_data['traffic_limit_gb']} GB
• Срок действия: до {expiry_date.strftime('%d.%m.%Y')}
• Макс. устройств: 2

🔗 Ссылка на подписку (нажмите чтобы скопировать):
`{subscription_url}`

📥 Инструкция:
1. Установите V2RayNG (Android) / Shadowrocket (iOS) / v2rayN (Windows)
2. Нажмите на ссылку выше - она скопируется
3. В приложении выберите "Добавить подписку" или "Import from URL"
4. Вставьте ссылку и обновите подписку
5. Подключайтесь!
"""
        
        keyboard = [
            [InlineKeyboardButton("🔙 Главное меню", callback_data="back_to_main")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(message, parse_mode='Markdown', reply_markup=reply_markup)
        

    except Exception as e:
        logger.error(f"Ошибка создания VPN для пользователя {user_id}: {e}")
        await query.edit_message_text(
            "❌ Произошла ошибка при создании VPN.\n"
            "Попробуйте позже или свяжитесь с администратором."
        )


async def recreate_vpn_for_user(query, user_id: int, context: ContextTypes.DEFAULT_TYPE):
    """Пересоздание VPN клиента для пользователя (замена старой конфигурации на подписку)"""
    try:
        await query.edit_message_text("⏳ Пересоздаю VPN конфигурацию, пожалуйста подождите...")
        
        # Получаем старый клиент
        existing_client = await db.get_user_vpn_client(user_id)
        if not existing_client:
            await query.edit_message_text(
                "❌ Не найден активный VPN клиент.\n"
                "Создайте новый через главное меню."
            )
            return
        
        # Удаляем старый клиент из 3x-ui
        if not xui_client.remove_client(existing_client['email'], config.INBOUND_ID):
            await query.edit_message_text(
                "❌ Не удалось удалить старый VPN клиент.\n"
                "Попробуйте позже или свяжитесь с администратором."
            )
            return

        # Деактивируем старый клиент в БД
        await db.deactivate_vpn_client(existing_client['email'])
        
        # Генерация email для нового клиента
        email = build_client_label(query.from_user)
        
        # Авторизация в 3x-ui
        if not xui_client.session_cookie:
            if not xui_client.login():
                await query.edit_message_text(
                    "❌ Ошибка подключения к VPN серверу.\n"
                    "Пожалуйста, попробуйте позже или свяжитесь с администратором."
                )
                return
        
        # Расчет оставшихся дней от текущего срока
        now_ts = datetime.now().timestamp()
        remaining_seconds = (existing_client['expiry_time'] / 1000) - now_ts
        remaining_days = max(1, int(remaining_seconds // 86400))

        # Создание нового клиента
        client_data = xui_client.add_client(
            email=email,
            inbound_id=config.INBOUND_ID,
            traffic_limit_gb=config.TRAFFIC_LIMIT_GB,
            expiry_days=remaining_days
        )
        
        if not client_data:
            await query.edit_message_text(
                "❌ Ошибка создания VPN клиента.\n"
                "Пожалуйста, попробуйте позже или свяжитесь с администратором."
            )
            return
        
        # Сохранение в БД
        await db.add_vpn_client(
            telegram_id=user_id,
            email=email,
            uuid=client_data['uuid'],
            config=client_data['subscription_url'],
            expiry_time=client_data['expiry_time'],
            traffic_limit_gb=client_data['traffic_limit_gb']
        )
        
        # Отправка ссылки на подписку
        subscription_url = client_data['subscription_url']
        expiry_date = datetime.fromtimestamp(client_data['expiry_time'] / 1000)
        
        message = f"""
✅ VPN успешно пересоздан!

📊 Параметры:
• Лимит трафика: {client_data['traffic_limit_gb']} GB
• Срок действия: до {expiry_date.strftime('%d.%m.%Y')}
• Макс. устройств: 2

🔗 Ссылка на подписку (нажмите чтобы скопировать):
`{subscription_url}`

📥 Инструкция:
1. Установите V2RayNG (Android) / Shadowrocket (iOS) / v2rayN (Windows)
2. Нажмите на ссылку выше - она скопируется
3. В приложении выберите "Добавить подписку" или "Import from URL"
4. Вставьте ссылку и обновите подписку
5. Подключайтесь!
"""
        
        keyboard = [
            [InlineKeyboardButton("🔙 Главное меню", callback_data="back_to_main")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(message, parse_mode='Markdown', reply_markup=reply_markup)
        

    except Exception as e:
        logger.error(f"Ошибка пересоздания VPN для пользователя {user_id}: {e}")
        await query.edit_message_text(
            "❌ Произошла ошибка при пересоздании VPN.\n"
            "Попробуйте позже или свяжитесь с администратором."
        )


async def show_my_vpn(query, user_id: int):
    """Показать информацию о VPN пользователя"""
    try:
        vpn_client = await db.get_user_vpn_client(user_id)
        
        if not vpn_client:
            await query.edit_message_text(
                "❌ У вас нет активного VPN клиента.\n"
                "Создайте новый через главное меню."
            )
            return
        
        # Получение информации о клиенте из VPN API
        client_info = xui_client.get_client_info(vpn_client['email'], config.INBOUND_ID)
        
        if client_info:
            expiry_time = client_info['expiry_time']
            traffic_limit_gb = client_info['traffic_limit_gb']
        else:
            # Fallback на БД если VPN API недоступна
            expiry_time = vpn_client['expiry_time']
            traffic_limit_gb = vpn_client['traffic_limit_gb']
            logger.warning(f"Не удалось получить информацию из VPN API для клиента {vpn_client['email']}, используем данные из БД")
        
        # Получение статистики использования
        stats = xui_client.get_client_stats(vpn_client['email'])
        
        expiry_date = datetime.fromtimestamp(expiry_time / 1000)
        created_date = datetime.fromisoformat(vpn_client['created_at'])
        
        message = f"""
📊 Информация о вашем VPN

🆔 ID: `{vpn_client['email']}`
📅 Создан: {created_date.strftime('%d.%m.%Y %H:%M')}
⏰ Действителен до: {expiry_date.strftime('%d.%m.%Y')}
📦 Лимит трафика: {traffic_limit_gb:.0f} GB
"""
        
        if stats:
            used_gb = stats['total'] / (1024 * 1024 * 1024)
            remaining_gb = traffic_limit_gb - used_gb
            
            message += f"""
📈 Использовано: {used_gb:.2f} GB
📉 Осталось: {remaining_gb:.2f} GB
✅ Статус: {'Активен' if stats['enable'] else 'Неактивен'}
"""
        
        keyboard = [
            [InlineKeyboardButton("🔗 Получить подписку", callback_data="get_config")],
            [InlineKeyboardButton("🔙 Главное меню", callback_data="back_to_main")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(message, parse_mode='Markdown', reply_markup=reply_markup)
        
    except Exception as e:
        logger.error(f"Ошибка получения информации VPN для пользователя {user_id}: {e}")
        await query.edit_message_text("❌ Ошибка получения информации о VPN")


async def send_config(query, user_id: int, context: ContextTypes.DEFAULT_TYPE):
    """Отправка конфигурации пользователю"""
    try:
        vpn_client = await db.get_user_vpn_client(user_id)
        
        if not vpn_client:
            await query.edit_message_text("❌ VPN клиент не найден")
            return
        
        # Получаем информацию о клиенте из VPN API
        client_info = xui_client.get_client_info(vpn_client['email'], config.INBOUND_ID)
        
        if not client_info:
            # Fallback на БД если VPN API недоступна
            subscription_url = vpn_client['config']
            logger.warning(f"Не удалось получить информацию из VPN API для клиента {vpn_client['email']}, используем данные из БД")
        else:
            subscription_url = client_info['subscription_url']
        
        message = f"""
📱 Ваша ссылка на подписку VPN:

`{subscription_url}`

Скопируйте и добавьте как subscription (подписку) в приложении V2RayNG, Shadowrocket или v2rayN.
"""
        
        keyboard = [
            [InlineKeyboardButton("🔙 Назад", callback_data="my_vpn")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(message, parse_mode='Markdown', reply_markup=reply_markup)
        

    except Exception as e:
        logger.error(f"Ошибка отправки конфигурации: {e}")
        await query.edit_message_text("❌ Ошибка получения конфигурации")




async def show_help(query):
    """Показать помощь"""
    help_text = """
ℹ️ Помощь по использованию бота

🚀 Создать VPN - создание новой VPN конфигурации
📊 Мой VPN - информация о вашем VPN
� Получить подписку - повторная отправка ссылки на подписку

📱 Рекомендуемые приложения:
• Android: V2RayNG, V2Ray, Happ
• iOS: Shadowrocket, Quantumult
• Windows: V2RayN, Clash for Windows, Hiddify
• macOS: V2RayU, ClashX

❓ Проблемы с подключением?
Свяжитесь с администратором: @Sv200m или @Stayleq
"""
    
    keyboard = [
        [InlineKeyboardButton("🔙 Главное меню", callback_data="back_to_main")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(help_text, reply_markup=reply_markup)


async def show_admin_panel(query):
    """Показать админ панель"""
    keyboard = [
        [InlineKeyboardButton("📊 Статистика", callback_data="admin_stats")],
        [InlineKeyboardButton("👥 Все пользователи", callback_data="admin_users")],
        [InlineKeyboardButton("⏰ Изменить срок", callback_data="admin_set_expiry")],
        [InlineKeyboardButton("📦 Изменить лимит ГБ", callback_data="admin_set_traffic")],
        [InlineKeyboardButton("🔙 Главное меню", callback_data="back_to_main")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text("👨‍💼 Панель администратора", reply_markup=reply_markup)


async def show_stats(query):
    """Показать статистику"""
    try:
        stats = await db.get_stats()
        
        message = f"""
📊 Статистика бота

👥 Всего пользователей: {stats['total_users']}
✅ Активных клиентов: {stats['active_clients']}
"""
        
        keyboard = [
            [InlineKeyboardButton("🔙 Админ панель", callback_data="admin_panel")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(message, reply_markup=reply_markup)
        
    except Exception as e:
        logger.error(f"Ошибка получения статистики: {e}")
        await query.edit_message_text("❌ Ошибка получения статистики")


async def show_all_users(query, context: ContextTypes.DEFAULT_TYPE = None):
    """Показать всех пользователей"""
    try:
        clients = await db.get_all_active_clients()
        admin_action = None
        if context:
            admin_action = context.user_data.get('admin_action')
        
        if not clients:
            message = "📝 Активных клиентов нет"
        else:
            if admin_action == 'set_expiry':
                message = "⏰ Список клиентов для изменения срока подписки:\n\n"
            elif admin_action == 'set_traffic':
                message = "📦 Список клиентов для изменения лимита трафика:\n\n"
            else:
                message = "👥 Активные клиенты:\n\n"
            
            for client in clients[:50]:  # Показываем до 50
                username = client.get('username', 'Без username')
                first_name = client.get('first_name', 'Без имени')
                telegram_id = client['telegram_id']
                email = client['email']
                created = datetime.fromisoformat(client['created_at'])
                message += f"• {first_name} (@{username})\n"
                message += f"  telegram_id: {telegram_id}\n"
                message += f"  email: {email}\n"
                message += f"  Создан: {created.strftime('%d.%m.%Y')}\n\n"
            
            if admin_action == 'set_expiry':
                message += "\n⏰ Отправьте сообщение в формате: <telegram_id> <days>\n"
                message += "Пример: 123456789 30"
            elif admin_action == 'set_traffic':
                message += "\n📦 Отправьте сообщение в формате: <telegram_id> <gb>\n"
                message += "Пример: 123456789 50"
        
        keyboard = [
            [InlineKeyboardButton("🔙 Админ панель", callback_data="admin_panel")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(message, reply_markup=reply_markup)
        
    except Exception as e:
        logger.error(f"Ошибка получения пользователей: {e}")
        await query.edit_message_text("❌ Ошибка получения списка пользователей")


async def prompt_set_expiry(query, context: ContextTypes.DEFAULT_TYPE):
    """Запросить данные для изменения срока (устаревшая функция, используйте show_all_users вместо этого)"""
    context.user_data['admin_action'] = 'set_expiry'
    await query.edit_message_text(
        "⏰ Изменение срока подписки\n"
        "Отправьте сообщение в формате: <telegram_id> <days>\n"
        "Пример: 123456789 30"
    )


async def prompt_set_traffic(query, context: ContextTypes.DEFAULT_TYPE):
    """Запросить данные для изменения лимита (устаревшая функция, используйте show_all_users вместо этого)"""
    context.user_data['admin_action'] = 'set_traffic'
    await query.edit_message_text(
        "📦 Изменение лимита трафика\n"
        "Отправьте сообщение в формате: <telegram_id> <gb>\n"
        "Пример: 123456789 50"
    )


async def admin_text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка ввода администратора"""
    user = update.effective_user
    if not user or not is_admin(user.id):
        return

    action = context.user_data.get('admin_action')
    if not action:
        return

    text = (update.message.text or '').strip()
    parts = text.split()
    if len(parts) != 2:
        await update.message.reply_text(
            "❌ Неверный формат. Используйте: <telegram_id> <value>"
        )
        return

    try:
        target_user_id = int(parts[0])
        value = int(parts[1])
    except ValueError:
        await update.message.reply_text("❌ telegram_id и value должны быть числами")
        return

    if value <= 0:
        await update.message.reply_text("❌ Значение должно быть больше 0")
        return

    vpn_client = await db.get_user_vpn_client(target_user_id)
    if not vpn_client:
        await update.message.reply_text("❌ Активный VPN клиент не найден")
        return

    if action == 'set_expiry':
        new_expiry_time = int((datetime.now() + timedelta(days=value)).timestamp() * 1000)
        ok = xui_client.update_client(
            email=vpn_client['email'],
            inbound_id=config.INBOUND_ID,
            traffic_limit_gb=vpn_client['traffic_limit_gb'],
            expiry_time=new_expiry_time
        )
        if not ok:
            await update.message.reply_text("❌ Не удалось обновить срок в 3x-ui")
            return

        await db.update_vpn_client_settings(
            email=vpn_client['email'],
            expiry_time=new_expiry_time,
            traffic_limit_gb=vpn_client['traffic_limit_gb']
        )
        context.user_data.pop('admin_action', None)
        expiry_date = datetime.fromtimestamp(new_expiry_time / 1000)
        await update.message.reply_text(
            f"✅ Срок подписки обновлен\n"
            f"🆔 ID клиента: `{vpn_client['email']}`\n"
            f"📅 Новая дата истечения: {expiry_date.strftime('%d.%m.%Y')}",
            parse_mode='Markdown'
        )
        return

    if action == 'set_traffic':
        ok = xui_client.update_client(
            email=vpn_client['email'],
            inbound_id=config.INBOUND_ID,
            traffic_limit_gb=value,
            expiry_time=vpn_client['expiry_time']
        )
        if not ok:
            await update.message.reply_text("❌ Не удалось обновить лимит в 3x-ui")
            return

        await db.update_vpn_client_settings(
            email=vpn_client['email'],
            expiry_time=vpn_client['expiry_time'],
            traffic_limit_gb=value
        )
        context.user_data.pop('admin_action', None)
        await update.message.reply_text(
            f"✅ Лимит трафика обновлен\n"
            f"🆔 ID клиента: `{vpn_client['email']}`\n"
            f"📦 Новый лимит: {value} GB",
            parse_mode='Markdown'
        )
        return


async def back_to_main_menu(query, user_id: int):
    """Вернуться в главное меню"""
    vpn_client = await db.get_user_vpn_client(user_id)
    
    keyboard = []
    
    if vpn_client:
        keyboard.append([InlineKeyboardButton("📊 Мой VPN", callback_data="my_vpn")])
        keyboard.append([InlineKeyboardButton("🔄 Получить конфигурацию", callback_data="get_config")])
        keyboard.append([InlineKeyboardButton("🔄 Пересоздать VPN", callback_data="recreate_vpn")])
    else:
        keyboard.append([InlineKeyboardButton("🚀 Создать VPN", callback_data="create_vpn")])
    
    keyboard.append([InlineKeyboardButton("ℹ️ Помощь", callback_data="help")])
    
    if is_admin(user_id):
        keyboard.append([InlineKeyboardButton("👨‍💼 Админ панель", callback_data="admin_panel")])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text("🏠 Главное меню", reply_markup=reply_markup)


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик ошибок"""
    logger.error(f"Update {update} caused error {context.error}")


def main():
    """Запуск бота"""
    # Инициализация базы данных
    import asyncio
    asyncio.run(db.init_db())
    
    # Создание event loop для Python 3.11+
    try:
        loop = asyncio.get_event_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
    
    # Создание приложения
    application = Application.builder().token(config.TELEGRAM_BOT_TOKEN).build()
    
    # Регистрация обработчиков
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CallbackQueryHandler(button_callback))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, admin_text_handler))
    
    # Обработчик ошибок
    application.add_error_handler(error_handler)
    
    # Запуск бота
    logger.info("Бот запущен!")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()
