"""
3x-ui API Client
"""
import requests
import json
import logging
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
import uuid

logger = logging.getLogger(__name__)


class XUIClient:
    """Клиент для работы с 3x-ui API"""
    
    def __init__(self, host: str, port: str, username: str, password: str):
        self.host = host.rstrip('/')
        self.port = port
        self.username = username
        self.password = password
        
        # Правильное формирование base_url с учетом пути
        from urllib.parse import urlparse, urlunparse
        parsed = urlparse(self.host)
        
        # Если порт не указан в host, добавляем его
        if ':' not in parsed.netloc or parsed.netloc.endswith(':'):
            netloc = f"{parsed.netloc.rstrip(':')}:{self.port}"
        else:
            netloc = parsed.netloc
        
        # Собираем URL обратно
        self.base_url = urlunparse((
            parsed.scheme,
            netloc,
            parsed.path,
            '', '', ''
        ))
        
        self.session = requests.Session()
        self.session_cookie = None
        
    def login(self) -> bool:
        """Авторизация в панели 3x-ui"""
        try:
            url = f"{self.base_url}/login"
            data = {
                'username': self.username,
                'password': self.password
            }
            
            response = self.session.post(url, data=data, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    self.session_cookie = self.session.cookies.get_dict()
                    logger.info("Успешная авторизация в 3x-ui")
                    return True
                else:
                    logger.error(f"Ошибка авторизации: {result.get('msg')}")
                    return False
            else:
                logger.error(f"Ошибка HTTP при авторизации: {response.status_code}")
                return False
                
        except Exception as e:
            logger.error(f"Исключение при авторизации: {e}")
            return False
    
    def add_client(self, email: str, inbound_id: int, traffic_limit_gb: int, expiry_days: int) -> Optional[Dict[str, Any]]:
        """
        Создание нового VPN клиента
        
        Args:
            email: Email/идентификатор клиента
            inbound_id: ID inbound в 3x-ui
            traffic_limit_gb: Лимит трафика в GB
            expiry_days: Срок действия в днях
            
        Returns:
            Словарь с данными клиента или None при ошибке
        """
        try:
            # Проверка авторизации
            if not self.session_cookie:
                if not self.login():
                    return None
            
            # Генерация UUID для клиента
            client_uuid = str(uuid.uuid4())
            
            # Генерация subId для подписки (короткий уникальный ID)
            import secrets
            sub_id = secrets.token_urlsafe(16)
            
            # Расчет срока действия (в миллисекундах)
            expiry_time = int((datetime.now() + timedelta(days=expiry_days)).timestamp() * 1000)
            
            # Расчет лимита трафика (в байтах)
            traffic_limit_bytes = traffic_limit_gb * 1024 * 1024 * 1024
            
            # Получение информации о inbound
            inbound = self.get_inbound(inbound_id)
            if not inbound:
                logger.error(f"Не удалось получить информацию о inbound {inbound_id}")
                return None
            
            # Формирование настроек клиента
            settings = json.loads(inbound.get('settings', '{}'))
            clients = settings.get('clients', [])
            
            # Создание нового клиента
            new_client = {
                "id": client_uuid,
                "alterId": 0,
                "email": email,
                "limitIp": 2,  # Лимит одновременных подключений
                "totalGB": traffic_limit_bytes,
                "expiryTime": expiry_time,
                "enable": True,
                "tgId": "",
                "subId": sub_id
            }
            
            clients.append(new_client)
            settings['clients'] = clients
            
            # Обновление inbound
            url = f"{self.base_url}/panel/api/inbounds/update/{inbound_id}"
            
            update_data = {
                "up": inbound.get('up', 0),
                "down": inbound.get('down', 0),
                "total": inbound.get('total', 0),
                "remark": inbound.get('remark', ''),
                "enable": inbound.get('enable', True),
                "expiryTime": inbound.get('expiryTime', 0),
                "listen": inbound.get('listen', ''),
                "port": inbound.get('port'),
                "protocol": inbound.get('protocol'),
                "settings": json.dumps(settings),
                "streamSettings": inbound.get('streamSettings', ''),
                "sniffing": inbound.get('sniffing', '')
            }
            
            response = self.session.post(url, json=update_data, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    logger.info(f"Клиент {email} успешно создан")
                    
                    # Формирование subscription URL с путем /sub/
                    from urllib.parse import urlparse
                    parsed = urlparse(self.host)
                    subscription_url = f"{parsed.scheme}://{parsed.hostname}/sub/{sub_id}"
                    
                    return {
                        'uuid': client_uuid,
                        'email': email,
                        'subscription_url': subscription_url,
                        'sub_id': sub_id,
                        'expiry_time': expiry_time,
                        'traffic_limit_gb': traffic_limit_gb
                    }
                else:
                    logger.error(f"Ошибка создания клиента: {result.get('msg')}")
                    return None
            else:
                logger.error(f"Ошибка HTTP при создании клиента: {response.status_code}")
                return None
                
        except Exception as e:
            logger.error(f"Исключение при создании клиента: {e}")
            return None

    def remove_client(self, email: str, inbound_id: int) -> bool:
        """Удаление клиента из inbound по email"""
        try:
            if not self.session_cookie:
                if not self.login():
                    return False

            inbound = self.get_inbound(inbound_id)
            if not inbound:
                logger.error(f"Не удалось получить информацию о inbound {inbound_id}")
                return False

            settings = json.loads(inbound.get('settings', '{}'))
            clients = settings.get('clients', [])
            filtered_clients = [client for client in clients if client.get('email') != email]

            if len(filtered_clients) == len(clients):
                logger.info(f"Клиент {email} не найден для удаления")
                return False

            settings['clients'] = filtered_clients

            url = f"{self.base_url}/panel/api/inbounds/update/{inbound_id}"
            update_data = {
                "up": inbound.get('up', 0),
                "down": inbound.get('down', 0),
                "total": inbound.get('total', 0),
                "remark": inbound.get('remark', ''),
                "enable": inbound.get('enable', True),
                "expiryTime": inbound.get('expiryTime', 0),
                "listen": inbound.get('listen', ''),
                "port": inbound.get('port'),
                "protocol": inbound.get('protocol'),
                "settings": json.dumps(settings),
                "streamSettings": inbound.get('streamSettings', ''),
                "sniffing": inbound.get('sniffing', '')
            }

            response = self.session.post(url, json=update_data, timeout=10)
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    logger.info(f"Клиент {email} успешно удален")
                    return True

            logger.error(f"Ошибка удаления клиента: {response.status_code}")
            return False

        except Exception as e:
            logger.error(f"Исключение при удалении клиента: {e}")
            return False

    def update_client(self, email: str, inbound_id: int, traffic_limit_gb: int, expiry_time: int) -> bool:
        """Обновление лимита и срока клиента"""
        try:
            if not self.session_cookie:
                if not self.login():
                    return False

            inbound = self.get_inbound(inbound_id)
            if not inbound:
                logger.error(f"Не удалось получить информацию о inbound {inbound_id}")
                return False

            settings = json.loads(inbound.get('settings', '{}'))
            clients = settings.get('clients', [])
            updated = False

            traffic_limit_bytes = traffic_limit_gb * 1024 * 1024 * 1024

            for client in clients:
                if client.get('email') == email:
                    client['totalGB'] = traffic_limit_bytes
                    client['expiryTime'] = expiry_time
                    updated = True
                    break

            if not updated:
                logger.error(f"Клиент {email} не найден для обновления")
                return False

            settings['clients'] = clients

            url = f"{self.base_url}/panel/api/inbounds/update/{inbound_id}"
            update_data = {
                "up": inbound.get('up', 0),
                "down": inbound.get('down', 0),
                "total": inbound.get('total', 0),
                "remark": inbound.get('remark', ''),
                "enable": inbound.get('enable', True),
                "expiryTime": inbound.get('expiryTime', 0),
                "listen": inbound.get('listen', ''),
                "port": inbound.get('port'),
                "protocol": inbound.get('protocol'),
                "settings": json.dumps(settings),
                "streamSettings": inbound.get('streamSettings', ''),
                "sniffing": inbound.get('sniffing', '')
            }

            response = self.session.post(url, json=update_data, timeout=10)
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    logger.info(f"Клиент {email} успешно обновлен")
                    return True

            logger.error(f"Ошибка обновления клиента: {response.status_code}")
            return False

        except Exception as e:
            logger.error(f"Исключение при обновлении клиента: {e}")
            return False
    
    def get_inbound(self, inbound_id: int) -> Optional[Dict[str, Any]]:
        """Получение информации о inbound"""
        try:
            url = f"{self.base_url}/panel/api/inbounds/get/{inbound_id}"
            response = self.session.get(url, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    return result.get('obj')
            
            return None
            
        except Exception as e:
            logger.error(f"Ошибка получения inbound: {e}")
            return None
    
    def get_client_stats(self, email: str) -> Optional[Dict[str, Any]]:
        """Получение статистики клиента"""
        try:
            url = f"{self.base_url}/panel/api/inbounds/getClientTraffics/{email}"
            response = self.session.get(url, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    obj = result.get('obj')
                    if obj:
                        return {
                            'upload': obj.get('up', 0),
                            'download': obj.get('down', 0),
                            'total': obj.get('up', 0) + obj.get('down', 0),
                            'enable': obj.get('enable', False)
                        }
            
            return None
            
        except Exception as e:
            logger.error(f"Ошибка получения статистики: {e}")
            return None
    
    def get_client_info(self, email: str, inbound_id: int) -> Optional[Dict[str, Any]]:
        """Получение информации о клиенте (включая subscription URL и expiry_time)"""
        try:
            if not self.session_cookie:
                if not self.login():
                    return None
            
            inbound = self.get_inbound(inbound_id)
            if not inbound:
                logger.error(f"Не удалось получить информацию о inbound {inbound_id}")
                return None
            
            settings = json.loads(inbound.get('settings', '{}'))
            clients = settings.get('clients', [])
            
            for client in clients:
                if client.get('email') == email:
                    # Получаем sub_id из клиента (если есть)
                    sub_id = client.get('subId', '')
                    if not sub_id:
                        # Если нет sub_id, пытаемся сформировать subscription URL
                        logger.warning(f"subId не найден для клиента {email}")
                        return None
                    
                    # Формирование subscription URL
                    from urllib.parse import urlparse
                    parsed = urlparse(self.host)
                    subscription_url = f"{parsed.scheme}://{parsed.hostname}/sub/{sub_id}"
                    
                    return {
                        'email': client.get('email'),
                        'subscription_url': subscription_url,
                        'expiry_time': client.get('expiryTime'),
                        'traffic_limit_gb': client.get('totalGB', 0) / (1024 * 1024 * 1024),
                        'enable': client.get('enable', False),
                        'subId': sub_id
                    }
            
            logger.error(f"Клиент {email} не найден в inbound {inbound_id}")
            return None
            
        except Exception as e:
            logger.error(f"Ошибка получения информации о клиенте: {e}")
            return None
    
    def _generate_config(self, inbound: Dict[str, Any], client: Dict[str, Any]) -> str:
        """Генерация конфигурации для клиента"""
        try:
            protocol = inbound.get('protocol', 'vmess')
            port = inbound.get('port')
            
            # Извлечение настроек потока
            stream_settings = json.loads(inbound.get('streamSettings', '{}'))
            network = stream_settings.get('network', 'tcp')
            security = stream_settings.get('security', 'none')
            
            # Получение адреса сервера
            server_address = self.host.replace('https://', '').replace('http://', '').split(':')[0]
            
            if protocol == 'vmess':
                config = {
                    "v": "2",
                    "ps": f"VPN - {client['email']}",
                    "add": server_address,
                    "port": str(port),
                    "id": client['id'],
                    "aid": "0",
                    "net": network,
                    "type": "none",
                    "host": "",
                    "path": stream_settings.get('wsSettings', {}).get('path', '/'),
                    "tls": security,
                    "sni": ""
                }
                
                config_json = json.dumps(config, ensure_ascii=False)
                import base64
                config_base64 = base64.b64encode(config_json.encode()).decode()
                return f"vmess://{config_base64}"
            
            elif protocol == 'vless':
                path = stream_settings.get('wsSettings', {}).get('path', '/')
                return f"vless://{client['id']}@{server_address}:{port}?type={network}&security={security}&path={path}#{client['email']}"
            
            else:
                return f"{protocol}://{client['id']}@{server_address}:{port}"
                
        except Exception as e:
            logger.error(f"Ошибка генерации конфига: {e}")
            return ""
