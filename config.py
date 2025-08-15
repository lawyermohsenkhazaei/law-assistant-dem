import os

TELEGRAM_TOKEN: str = os.environ.get("TELEGRAM_TOKEN", "")
APP_BASE_URL: str = os.environ.get("APP_BASE_URL", "").rstrip('/')
WEBHOOK_PATH: str = os.environ.get("WEBHOOK_PATH", "")
WEBHOOK_SECRET: str = os.environ.get("WEBHOOK_SECRET", "")
ADMIN_USERNAMES: str = os.environ.get("ADMIN_USERNAMES", "")
