import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "temporary-demo-only")
    ADMIN_PASSWORD_HASH = os.environ.get("ADMIN_PASSWORD_HASH", "")
    COOKIE_SECURE = True
    TELEGRAM_BOT_TOKEN = ""
    TELEGRAM_CHAT_ID = ""
