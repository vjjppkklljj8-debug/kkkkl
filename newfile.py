from telegram import ReplyKeyboardMarkup, KeyboardButton, Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = "8992128813:AAEKI4NO2zPYpXKv67YWdm22EqpKMptOQlY"

# رسالة start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    buttons = [
        [KeyboardButton("📥 تحميل فيديو"), KeyboardButton("🎵 تحميل اغنية")],
        [KeyboardButton("🔥 قنواتنا"), KeyboardButton("👤 المطور")],
        [KeyboardButton("⚡️ مميزات البوت")]
    ]

    keyboard = ReplyKeyboardMarkup(
        buttons,
        resize_keyboard=True
    )

    await update.message.reply_text(
        "✨ اهلاً بك في البوت الاحترافي\nاختر من الأزرار بالأسفل 👇",
        reply_markup=keyboard
    )

# ردود الأزرار
async def messages(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text

    if text == "📥 تحميل فيديو":
        await update.message.reply_text(
            "📥 ارسل رابط الفيديو حتى احمله لك"
        )

    elif text == "🎵 تحميل اغنية":
        await update.message.reply_text(
            "🎵 ارسل رابط الاغنية"
        )

    elif text == "🔥 قنواتنا":
        await update.message.reply_text(
            "🔥 رابط قناتنا:\nhttps://t.me/yourchannel"
        )

    elif text == "👤 المطور":
        await update.message.reply_text(
            "👤 المطور:\n@username"
        )

    elif text == "⚡️ مميزات البوت":
        await update.message.reply_text(
            "⚡️ مميزات البوت:\n"
            "• تحميل سريع\n"
            "• دعم اغلب المواقع\n"
            "• جودة عالية\n"
            "• مجاني بالكامل"
        )

# تشغيل البوت
app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, messages))

print("البوت شغال ✅")

app.run_polling()