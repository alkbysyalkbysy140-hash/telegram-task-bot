from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

MAX_USERS = 20
accepted_users = set()
completed_users = set()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 أهلاً بك في بوت المهام\n\n"
        "اضغط /task للاشتراك في مهمة اليوم"
    )

async def task(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if user_id in accepted_users:
        await update.message.reply_text("⚠️ أنت مسجل مسبقًا بالمهمة")
        return

    if len(accepted_users) >= MAX_USERS:
        await update.message.reply_text("❌ عذرًا، اكتمل العدد المطلوب للمهمة")
        return

    accepted_users.add(user_id)
    await update.message.reply_text(
        "✅ تم قبولك في المهمة\n"
        "📸 أرسل كلمة (تم) + لقطة شاشة بعد التنفيذ"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text

    if user_id not in accepted_users:
        return

    if user_id in completed_users:
        await update.message.reply_text("✔️ تم استلام مشاركتك سابقًا")
        return

    if text and "تم" in text:
        completed_users.add(user_id)
        await update.message.reply_text(
            "🎉 تم استلام التنفيذ بنجاح\n"
            "💰 سيتم تسليم الأجر بعد المراجعة"
        )

def main():
    import os
    TOKEN = os.getenv("BOT_TOKEN")

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("task", task))
    app.add_handler(MessageHandler(filters.TEXT | filters.PHOTO, handle_message))

    app.run_polling()

if __name__ == "__main__":
    main()
