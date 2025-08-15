import asyncio
import json
from fastapi import FastAPI, Request, Response, status
from telegram import Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters

from bot import config
from bot.utils.logger import setup_logging
from bot.handlers.start import start
from bot.handlers.help import help_cmd
from bot.handlers.menu import menu_entry, menu_router
from bot.handlers.fallback import fallback

logger = setup_logging()

app = FastAPI(title="Legal Assistant Bot")

application: Application | None = None

@app.on_event("startup")
async def on_startup():
    global application
    if not config.TELEGRAM_TOKEN:
        logger.error("TELEGRAM_TOKEN is not set!")
        return

    application = Application.builder().token(config.TELEGRAM_TOKEN).build()

    # ثبت هندلرها
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_cmd))
    application.add_handler(CommandHandler("menu", menu_entry))
    application.add_handler(CallbackQueryHandler(menu_router, pattern=r"^menu:"))

    # هر پیام متنی ناشناخته
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, fallback))

    await application.initialize()
    await application.start()
    logger.info("Telegram Application started.")

@app.on_event("shutdown")
async def on_shutdown():
    global application
    if application is not None:
        await application.stop()
        await application.shutdown()
        logger.info("Telegram Application stopped.")

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/webhook/{path_token}")
async def telegram_webhook(request: Request, path_token: str):
    # بررسی مسیر امن
    if not config.WEBHOOK_PATH or path_token != config.WEBHOOK_PATH:
        return Response(status_code=status.HTTP_403_FORBIDDEN)

    # بررسی هدر Secret Token (درصورت تنظیم)
    secret = request.headers.get("X-Telegram-Bot-Api-Secret-Token")
    if config.WEBHOOK_SECRET and secret != config.WEBHOOK_SECRET:
        return Response(status_code=status.HTTP_403_FORBIDDEN)

    data = await request.json()
    if application is None:
        return Response(status_code=status.HTTP_503_SERVICE_UNAVAILABLE)

    update = Update.de_json(data, application.bot)
    await application.process_update(update)
    return {"ok": True}
