"""
Configuration module for VPN Telegram Bot
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Telegram Bot Settings
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
ADMIN_USER_IDS = [int(id.strip()) for id in os.getenv('ADMIN_USER_IDS', '').split(',') if id.strip()]

# 3x-ui Panel Settings
XUI_HOST = os.getenv('XUI_HOST')
XUI_PORT = os.getenv('XUI_PORT', '54321')
XUI_USERNAME = os.getenv('XUI_USERNAME')
XUI_PASSWORD = os.getenv('XUI_PASSWORD')

# VPN Settings
INBOUND_ID = int(os.getenv('INBOUND_ID', '1'))
TRAFFIC_LIMIT_GB = int(os.getenv('TRAFFIC_LIMIT_GB', '50'))
EXPIRY_DAYS = int(os.getenv('EXPIRY_DAYS', '30'))

# Database
DATABASE_PATH = 'vpn_users.db'

# Validation
if not TELEGRAM_BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN не установлен в .env файле")
if not XUI_HOST:
    raise ValueError("XUI_HOST не установлен в .env файле")
if not XUI_USERNAME or not XUI_PASSWORD:
    raise ValueError("XUI_USERNAME или XUI_PASSWORD не установлены в .env файле")
