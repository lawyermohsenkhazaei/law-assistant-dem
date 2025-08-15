from telegram import Update
from telegram.ext import ContextTypes

FALLBACK = (
    "پیام شما دریافت شد. برای دسترسی سریع به امکانات از /menu استفاده کنید."
)

async def fallback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message and update.message.text:
        await update.message.reply_text(FALLBACK)
