from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

WELCOME = (
    "سلام! به ربات «دستیار هوش مصنوعی حقوقی» خوش آمدید.\n\n"
    "⚠️ این سامانه مبتنی بر هوش مصنوعی است و جایگزین مشاورهٔ تخصصی وکیل نیست. "
    "برای تصمیم نهایی حقوقی، حتماً با وکیل متخصص مشورت کنید.\n\n"
    "برای مشاهدهٔ امکانات، دکمهٔ «منوی اصلی» را بزنید."
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("منوی اصلی", callback_data="menu:main")]
    ])
    if update.message:
        await update.message.reply_text(WELCOME, reply_markup=kb)
    elif update.callback_query:
        await update.callback_query.answer()
        await update.callback_query.edit_message_text(WELCOME, reply_markup=kb)
