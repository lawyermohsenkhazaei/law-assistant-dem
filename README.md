
# ربات دستیار هوش مصنوعی حقوقی — آمادهٔ دیپلوی روی Railway (Python + FastAPI + PTB)

این پکیج یک ربات تلگرام با Python و FastAPI و کتابخانهٔ `python-telegram-bot` است که برای **Webhook** طراحی شده و مستقیماً روی **Railway** دیپلوی می‌شود.

## امکانات نسخهٔ پایه
- پاسخ رسمی `/start` و `/help` به فارسی + هشدار «الزام مشورت با وکیل»
- منوی اولیه با ۳ سطح خدمات (پایه، حرفه‌ای، ویژه) و گزینهٔ «درخواست ارتباط با وکیل»
- ساختار ماژولار برای افزودن قابلیت‌ها (واتساپ، پرداخت، تولید خودکار شکواییه/قرارداد و…)
- امنیت Webhook با **Secret Token** و مسیر امن (Path Token)
- Health Check: مسیر `/health`

---

## مراحل سریع نصب (Railway)

### ۱) ساخت سرویس
- وارد Railway شوید و یک پروژه/سرویس جدید بسازید.
- سورس را از طریق GitHub (یا آپلود Repo) متصل کنید.

### ۲) تنظیم متغیرهای محیطی (Environment Variables)
در Railway → تب Variables موارد زیر را اضافه کنید:

- `TELEGRAM_TOKEN` : توکن جدید BotFather
- `APP_BASE_URL` : آدرس عمومی سرویس بعد از دیپلوی (مثلاً `https://your-service.up.railway.app`)
- `WEBHOOK_PATH` : یک رشتهٔ تصادفی امن برای مسیر وبهوک (مثل `LRLJLi67MAiBgIng`)
- `WEBHOOK_SECRET` : کلید سری برای هدر امنیتی تلگرام (مثلاً `5f9iT2q8VDoUIkvbFAfVWbbczf8gCiyp`)
- (اختیاری) `ADMIN_USERNAMES` : لیست یوزرنیم‌های مدیر با کاما

> **هشدار امنیتی:** توکن را هرگز داخل کد ننویسید؛ فقط در ENV نگه دارید.

### ۳) دیپلوی
- با هر Push به Repo، Railway خودکار دیپلوی می‌کند.
- پس از دیپلوی موفق، `APP_BASE_URL` را حتماً مقداردهی/به‌روز کنید.

### ۴) ست‌کردن Webhook
دو گزینه دارید:
1. از داخل Railway Shell دستور زیر را اجرا کنید:
```bash
python tools/set_webhook.py
```
2. یا با `curl` از لوکال خودتان:
```bash
curl -X POST "https://api.telegram.org/bot$TELEGRAM_TOKEN/setWebhook" \
  -d "url=$APP_BASE_URL/webhook/$WEBHOOK_PATH" \
  -d "secret_token=$WEBHOOK_SECRET"
```

موفقیت: باید پاسخ `{"ok": true}` برگردد.

### ۵) تست
- در تلگرام به ربات پیام `/start` بدهید.
- لاگ‌ها را در Railway مشاهده کنید.

---

## ساختار پروژه
```
.
├── app/
│   └── main.py                # FastAPI + اتصال به PTB + Webhook endpoint
├── bot/
│   ├── __init__.py
│   ├── config.py              # خواندن ENV و تنظیمات
│   ├── handlers/
│   │   ├── __init__.py
│   │   ├── start.py
│   │   ├── help.py
│   │   ├── menu.py
│   │   └── fallback.py
│   └── utils/
│       ├── __init__.py
│       ├── logger.py
│       └── auth.py
├── tools/
│   ├── set_webhook.py         # اسکریپت ست‌کردن وبهوک
│   └── delete_webhook.py      # اسکریپت حذف وبهوک
├── commands.json              # لیست دستورات BotFather
├── requirements.txt
├── Procfile                   # نقطه شروع اجرای سرویس
├── .env.example               # نمونه ENV
└── README.md
```

---

## نکته‌ها و توسعه
- برای افزودن قابلیت‌ها، فقط یک فایل جدید handler بسازید و در `app/main.py` ثبتش کنید.
- برای امنیت بیشتر، `WEBHOOK_PATH` و `WEBHOOK_SECRET` را دوره‌ای عوض کنید.
- برای تغییر منو/پیام‌ها، به `bot/handlers/menu.py` و `start.py` سر بزنید.
