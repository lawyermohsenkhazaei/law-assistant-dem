from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

def main_menu_kb():
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("سطح پایه", callback_data="menu:basic"),
            InlineKeyboardButton("سطح حرفه‌ای", callback_data="menu:pro"),
        ],
        [
            InlineKeyboardButton("سطح ویژه (Premium)", callback_data="menu:premium"),
        ],
        [
            InlineKeyboardButton("درخواست ارتباط با وکیل", callback_data="menu:contact"),
        ],
    ])

TEXTS = {
    "main": "منوی اصلی خدمات. یک گزینه را انتخاب کنید:",
    "basic": (
        "⭐ سطح پایه (رایگان/اقتصادی):\n"
        "• پاسخ‌های عمومی هوش مصنوعی\n"
        "• راهنمایی‌های ساده حقوقی\n"
        "• دسترسی به مطالب آموزشی پایه"
    ),
    "pro": (
        "🚀 سطح حرفه‌ای:\n"
        "• تحلیل عمیق‌تر پرونده\n"
        "• جست‌وجوی پیشرفته در قوانین\n"
        "• تولید پیش‌نویس‌های حقوقی (قرارداد/شکواییه)\n"
        "• اولویت پاسخ"
    ),
    "premium": (
        "👑 سطح ویژه (Premium):\n"
        "• ارتباط سریع با وکیل\n"
        "• گزارش‌های تحلیلی شخصی‌سازی شده\n"
        "• اعلان‌های فوری واتساپ/تلگرام\n"
        "• زمان‌بندی مشاوره"
    ),
    "contact": (
        "برای درخواست ارتباط با وکیل، لطفاً نیاز خود را کوتاه توضیح دهید تا به‌زودی با شما تماس گرفته شود."
    ),
}

async def menu_entry(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = TEXTS["main"]
    kb = main_menu_kb()
    if update.message:
        await update.message.reply_text(text, reply_markup=kb)
    else:
        q = update.callback_query
        await q.answer()
        await q.edit_message_text(text, reply_markup=kb)

async def menu_router(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    q = update.callback_query
    if not q:
        return
    await q.answer()
    data = q.data or ""
    _, key = data.split(":", 1)
    text = TEXTS.get(key, TEXTS["main"])
    # بازگشت به منو با همان کیبورد
    await q.edit_message_text(text, reply_markup=main_menu_kb())
