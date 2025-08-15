import asyncio
import os
from telegram import Bot

TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN", "")

async def main():
    if not TELEGRAM_TOKEN:
        raise SystemExit("Missing TELEGRAM_TOKEN")
    bot = Bot(TELEGRAM_TOKEN)
    ok = await bot.delete_webhook(drop_pending_updates=True)
    print("Delete webhook:", ok)

if __name__ == "__main__":
    asyncio.run(main())
