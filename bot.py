from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8679083701:AAG7CC0NdgxVHIS_FCBcShnKgQpEMrwnVW0"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom! Men sizning Telegram botingizman."
    )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

app.run_polling()
