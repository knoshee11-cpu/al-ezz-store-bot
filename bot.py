
import os
import requests
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎵 تيك توك", callback_data="tiktok")],
        [InlineKeyboardButton("📸 إنستغرام", callback_data="instagram")],
        [InlineKeyboardButton("📘 فيسبوك", callback_data="facebook")],
        [InlineKeyboardButton("📦 طلباتي", callback_data="orders")]
    ]

    await update.message.reply_text(
        "👑 أهلاً بك في متجر العز\n\n"
        "خدمات الرشق بأفضل الأسعار\n"
        "اختار المنصة المطلوبة:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data in ["tiktok", "instagram", "facebook"]:
        names = {
            "tiktok": "تيك توك",
            "instagram": "إنستغرام",
            "facebook": "فيسبوك"
        }
        await query.message.reply_text(
            f"اخترت {names[query.data]}.\n"
            "قائمة الخدمات قيد التجهيز."
        )

    elif query.data == "orders":
        await query.message.reply_text("لا توجد طلبات مسجلة حالياً.")

def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN is missing")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    app.run_polling()

if __name__ == "__main__":
    main()

