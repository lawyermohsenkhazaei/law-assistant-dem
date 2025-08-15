import asyncio
import os
from telegram import Bot

TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN", "")
APP_BASE_URL = os.environ.get("APP_BASE_URL", "").rstrip('/')
WEBHOOK_PATH = os.environ.get("WEBHOOK_PATH", "")
WEBHOOK_SECRET = os.environ.get("WEBHOOK_SECRET", "")

async def main():
    if not TELEGRAM_TOKEN or not APP_BASE_URL or not WEBHOOK_PATH:
        raise SystemExit("Missing TELEGRAM_TOKEN or APP_BASE_URL or WEBHOOK_PATH")
    bot = Bot(TELEGRAM_TOKEN)
    url = f"{APP_BASE_URL}/webhook/{WEBHOOK_PATH}"
    print("Setting webhook to:", url)
    ok = await bot.set_webhook(
        url=url,
        secret_token=WEBHOOK_SECRET if WEBHOOK_SECRET else None,
        allowed_updates=[
            "message", "edited_message", "callback_query",
            "chat_member", "my_chat_member"
        ],
    )
    print("OK?", ok)

if __name__ == "__main__":
    asyncio.run(main())
