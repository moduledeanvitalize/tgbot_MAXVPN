"""
Database module for storing user and VPN client information
"""
import aiosqlite
import logging
from datetime import datetime
from typing import Optional, Dict, Any, List

logger = logging.getLogger(__name__)


class Database:
    """Класс для работы с базой данных пользователей"""
    
    def __init__(self, db_path: str):
        self.db_path = db_path
        
    async def init_db(self):
        """Инициализация базы данных"""
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    telegram_id INTEGER PRIMARY KEY,
                    username TEXT,
                    first_name TEXT,
                    last_name TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    is_active INTEGER DEFAULT 1
                )
            """)
            
            await db.execute("""
                CREATE TABLE IF NOT EXISTS vpn_clients (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    telegram_id INTEGER,
                    email TEXT UNIQUE,
                    uuid TEXT,
                    config TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    expiry_time INTEGER,
                    traffic_limit_gb INTEGER,
                    is_active INTEGER DEFAULT 1,
                    FOREIGN KEY (telegram_id) REFERENCES users (telegram_id)
                )
            """)
            
            await db.commit()
            logger.info("База данных инициализирована")
    
    async def add_user(self, telegram_id: int, username: str = None, 
                      first_name: str = None, last_name: str = None) -> bool:
        """Добавление пользователя"""
        try:
            async with aiosqlite.connect(self.db_path) as db:
                await db.execute("""
                    INSERT OR IGNORE INTO users (telegram_id, username, first_name, last_name)
                    VALUES (?, ?, ?, ?)
                """, (telegram_id, username, first_name, last_name))
                await db.commit()
                return True
        except Exception as e:
            logger.error(f"Ошибка добавления пользователя: {e}")
            return False
    
    async def get_user(self, telegram_id: int) -> Optional[Dict[str, Any]]:
        """Получение информации о пользователе"""
        try:
            async with aiosqlite.connect(self.db_path) as db:
                db.row_factory = aiosqlite.Row
                async with db.execute("""
                    SELECT * FROM users WHERE telegram_id = ?
                """, (telegram_id,)) as cursor:
                    row = await cursor.fetchone()
                    if row:
                        return dict(row)
                    return None
        except Exception as e:
            logger.error(f"Ошибка получения пользователя: {e}")
            return None
    
    async def add_vpn_client(self, telegram_id: int, email: str, uuid: str, 
                            config: str, expiry_time: int, traffic_limit_gb: int) -> bool:
        """Добавление VPN клиента"""
        try:
            async with aiosqlite.connect(self.db_path) as db:
                await db.execute("""
                    INSERT INTO vpn_clients 
                    (telegram_id, email, uuid, config, expiry_time, traffic_limit_gb)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (telegram_id, email, uuid, config, expiry_time, traffic_limit_gb))
                await db.commit()
                return True
        except Exception as e:
            logger.error(f"Ошибка добавления VPN клиента: {e}")
            return False
    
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
                        return dict(row)
                    return None
        except Exception as e:
            logger.error(f"Ошибка получения VPN клиента: {e}")
            return None
    
    async def deactivate_vpn_client(self, email: str) -> bool:
        """Деактивация VPN клиента"""
        try:
            async with aiosqlite.connect(self.db_path) as db:
                await db.execute("""
                    UPDATE vpn_clients SET is_active = 0 WHERE email = ?
                """, (email,))
                await db.commit()
                return True
        except Exception as e:
            logger.error(f"Ошибка деактивации VPN клиента: {e}")
            return False

    async def update_vpn_client_settings(self, email: str, expiry_time: int, traffic_limit_gb: int) -> bool:
        """Обновление срока и лимита VPN клиента"""
        try:
            async with aiosqlite.connect(self.db_path) as db:
                await db.execute(
                    """
                    UPDATE vpn_clients
                    SET expiry_time = ?, traffic_limit_gb = ?
                    WHERE email = ? AND is_active = 1
                    """,
                    (expiry_time, traffic_limit_gb, email)
                )
                await db.commit()
                return True
        except Exception as e:
            logger.error(f"Ошибка обновления VPN клиента: {e}")
            return False
    
    async def get_all_active_clients(self) -> List[Dict[str, Any]]:
        """Получение всех активных клиентов"""
        try:
            async with aiosqlite.connect(self.db_path) as db:
                db.row_factory = aiosqlite.Row
                async with db.execute("""
                    SELECT vpn_clients.*, users.username, users.first_name 
                    FROM vpn_clients 
                    JOIN users ON vpn_clients.telegram_id = users.telegram_id
                    WHERE vpn_clients.is_active = 1
                    ORDER BY vpn_clients.created_at DESC
                """) as cursor:
                    rows = await cursor.fetchall()
                    return [dict(row) for row in rows]
        except Exception as e:
            logger.error(f"Ошибка получения активных клиентов: {e}")
            return []
    
    async def get_stats(self) -> Dict[str, int]:
        """Получение статистики"""
        try:
            async with aiosqlite.connect(self.db_path) as db:
                async with db.execute("SELECT COUNT(*) FROM users") as cursor:
                    total_users = (await cursor.fetchone())[0]
                
                async with db.execute("""
                    SELECT COUNT(*) FROM vpn_clients WHERE is_active = 1
                """) as cursor:
                    active_clients = (await cursor.fetchone())[0]
                
                return {
                    'total_users': total_users,
                    'active_clients': active_clients
                }
        except Exception as e:
            logger.error(f"Ошибка получения статистики: {e}")
            return {'total_users': 0, 'active_clients': 0}
