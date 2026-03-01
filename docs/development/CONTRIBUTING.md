# Contributing to VPN Telegram Bot

Спасибо за интерес к проекту! Мы рады любому вкладу в развитие бота.

## Как внести свой вклад

### Сообщение о багах

Если вы нашли баг:
1. Проверьте, не создан ли уже issue об этом баге
2. Создайте новый issue с подробным описанием:
   - Что произошло
   - Что ожидалось
   - Шаги для воспроизведения
   - Версия Python
   - Версия библиотек (`pip freeze`)
   - Логи ошибок

### Предложение улучшений

Для новых функций:
1. Создайте issue с описанием функции
2. Опишите, зачем это нужно
3. Предложите возможную реализацию
4. Дождитесь обсуждения перед началом работы

### Pull Requests

#### Процесс

1. Fork репозитория
2. Создайте ветку для вашей функции:
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. Внесите изменения
4. Следуйте стилю кода проекта
5. Напишите или обновите документацию
6. Создайте Pull Request

#### Требования к коду

- Код должен быть читаемым и с комментариями
- Следуйте PEP 8 для Python кода
- Добавьте docstrings к функциям:
  ```python
  def my_function(param: str) -> bool:
      """
      Краткое описание функции.
      
      Args:
          param: Описание параметра
          
      Returns:
          Описание возвращаемого значения
      """
      pass
  ```
- Обработайте возможные исключения
- Добавьте логирование для важных операций

#### Типы изменений

🐛 **Bug Fix** - исправление бага
```
git commit -m "fix: исправлена ошибка создания клиента"
```

✨ **Feature** - новая функция
```
git commit -m "feat: добавлена поддержка оплаты"
```

📝 **Documentation** - обновление документации
```
git commit -m "docs: обновлен README с новыми примерами"
```

🎨 **Style** - форматирование, не влияющее на логику
```
git commit -m "style: форматирование кода в database.py"
```

♻️ **Refactor** - рефакторинг кода
```
git commit -m "refactor: улучшена структура API клиента"
```

⚡ **Performance** - улучшение производительности
```
git commit -m "perf: оптимизированы запросы к БД"
```

✅ **Test** - добавление тестов
```
git commit -m "test: добавлены тесты для xui_api"
```

### Примеры вкладов

#### Добавление новой функции

```python
# bot.py

async def statistics_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Обработчик команды /stats
    Показывает статистику использования VPN пользователем
    """
    user_id = update.effective_user.id
    
    try:
        vpn_client = await db.get_user_vpn_client(user_id)
        
        if not vpn_client:
            await update.message.reply_text("❌ У вас нет VPN клиента")
            return
        
        stats = xui_client.get_client_stats(vpn_client['email'])
        
        if stats:
            used_gb = stats['total'] / (1024 ** 3)
            message = f"📊 Ваша статистика:\n\nИспользовано: {used_gb:.2f} GB"
            await update.message.reply_text(message)
        else:
            await update.message.reply_text("❌ Не удалось получить статистику")
            
    except Exception as e:
        logger.error(f"Ошибка в команде stats: {e}")
        await update.message.reply_text("❌ Произошла ошибка")
```

#### Улучшение существующей функции

```python
# xui_api.py

def _generate_config(self, inbound: Dict[str, Any], client: Dict[str, Any]) -> str:
    """Генерация конфигурации для клиента"""
    try:
        protocol = inbound.get('protocol', 'vmess')
        
        # Добавлена поддержка Trojan
        if protocol == 'trojan':
            return self._generate_trojan_config(inbound, client)
        
        # ... остальной код
```

#### Исправление бага

```python
# database.py

async def get_user_vpn_client(self, telegram_id: int) -> Optional[Dict[str, Any]]:
    """Получение VPN клиента пользователя"""
    try:
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute("""
                SELECT * FROM vpn_clients 
                WHERE telegram_id = ? AND is_active = 1
                ORDER BY created_at DESC LIMIT 1
            """, (telegram_id,)) as cursor:
                row = await cursor.fetchone()
                if row:
                    # FIX: Правильное преобразование Row в dict
                    return {key: row[key] for key in row.keys()}
                return None
    except Exception as e:
        logger.error(f"Ошибка получения VPN клиента: {e}")
        return None
```

### Области для вклада

Мы будем рады помощи в следующих областях:

#### Высокий приоритет
- [ ] Добавление тестов
- [ ] Улучшение обработки ошибок
- [ ] Поддержка больше протоколов VPN
- [ ] Оптимизация производительности

#### Средний приоритет
- [ ] Интеграция с платежными системами
- [ ] Реферальная система
- [ ] Мультиязычность
- [ ] Админ панель с расширенными возможностями
- [ ] Статистика и аналитика

#### Низкий приоритет
- [ ] Docker compose для быстрого развертывания
- [ ] CI/CD настройка
- [ ] Улучшение документации
- [ ] Примеры использования

### Стиль кода

#### Python

Следуйте PEP 8:
```python
# Хорошо
async def create_vpn_client(user_id: int, email: str) -> bool:
    """Создание VPN клиента для пользователя."""
    try:
        client = xui_client.add_client(email, INBOUND_ID, 50, 30)
        return client is not None
    except Exception as e:
        logger.error(f"Ошибка создания клиента: {e}")
        return False

# Плохо
async def createVPNClient(userId,email):
    client=xui_client.add_client(email,INBOUND_ID,50,30)
    return client!=None
```

#### Комментарии

```python
# Хорошо - объясняет "почему"
# Используем timestamp в миллисекундах, так как 3x-ui API ожидает именно такой формат
expiry_time = int((datetime.now() + timedelta(days=30)).timestamp() * 1000)

# Плохо - объясняет "что" (и так видно из кода)
# Умножаем на 1000
expiry_time = int((datetime.now() + timedelta(days=30)).timestamp() * 1000)
```

#### Docstrings

```python
def add_client(self, email: str, inbound_id: int, 
               traffic_limit_gb: int, expiry_days: int) -> Optional[Dict[str, Any]]:
    """
    Создание нового VPN клиента в панели 3x-ui.
    
    Args:
        email: Уникальный идентификатор клиента (обычно email или ID)
        inbound_id: ID inbound в панели 3x-ui для добавления клиента
        traffic_limit_gb: Лимит трафика в гигабайтах
        expiry_days: Срок действия клиента в днях
        
    Returns:
        Словарь с данными клиента (uuid, config, expiry_time) или None при ошибке
        
    Raises:
        ConnectionError: Если не удалось подключиться к панели
        
    Example:
        >>> client = xui_client.add_client("user@example.com", 1, 50, 30)
        >>> print(client['config'])
        vmess://...
    """
    pass
```

### Тестирование

Перед отправкой PR:

1. Проверьте, что код работает:
   ```bash
   python bot.py
   ```

2. Проверьте стиль кода:
   ```bash
   pip install pylint
   pylint bot.py xui_api.py database.py
   ```

3. Запустите тесты (если есть):
   ```bash
   pytest
   ```

### Документация

При добавлении новой функции обновите:
- README.md - если функция затрагивает основное использование
- DEVELOPERS.md - для технических деталей
- FAQ.md - для частых вопросов
- Комментарии в коде

### Коммуникация

- Будьте вежливы и уважительны
- Пишите понятно и по делу
- Принимайте конструктивную критику
- Обсуждайте идеи до начала работы

### Review

Ваш PR будет проверен на:
- Качество кода
- Соответствие стилю проекта
- Наличие документации
- Отсутствие багов
- Обратную совместимость

### Лицензия

Внося код в проект, вы соглашаетесь с MIT лицензией.

---

Спасибо за вклад в проект! 🎉
