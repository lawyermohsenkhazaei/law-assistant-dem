from telegram import Update
from telegram.ext import ContextTypes

HELP = (
    "راهنمای دستورات:\n"
    "/start — شروع و خوشامد\n"
    "/help — این راهنما\n"
    "/menu — منوی اصلی خدمات\n\n"
    "اگر دکمه‌ها نمایش داده نمی‌شوند، از /menu استفاده کنید."
)

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message:
        await update.message.reply_text(HELP)
