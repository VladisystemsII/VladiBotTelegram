# bot_prueba.py
import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 ¡Hola tigre! Tu bot funciona correctamente.")

if __name__ == '__main__':
    if not BOT_TOKEN:
        print("❌ No se encontró BOT_TOKEN en .env")
        exit()

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print("✅ Bot arrancando...")

    app.run_polling()
