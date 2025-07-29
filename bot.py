# bot.py
import os
from dotenv import load_dotenv
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    print("❌ BOT_TOKEN no encontrado. Verifica variables de entorno.")
    exit()


# 🧩 Función del menú principal
def obtener_menu_principal():
    return ReplyKeyboardMarkup(
        [
            ["🧑‍🎓 Estudiar en el exterior", "📍 Requisitos por país"],
            ["💰 Costos y financiamiento", "💬 Quiero hablar con alguien"],
            ["🛂 Quiero sacar visa", "🗺️ Navega los procesos paso a paso"],
            ["🔙 Salir del menú"],
        ],
        resize_keyboard=True,
    )


# 🟢 Comando /start con menú
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 ¡Hola! Soy tu asistente para estudiar en el exterior.\nElige una opción:",
        reply_markup=obtener_menu_principal()
    )


# 🧠 Función para manejar respuestas del menú
async def manejar_mensaje(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text

    if texto == "🧑‍🎓 Estudiar en el exterior":
        await update.message.reply_text("Perfecto, te explicaré cómo estudiar afuera...")
    elif texto == "📍 Requisitos por país":
        await update.message.reply_text("¿Para qué país quieres saber los requisitos?")
    elif texto == "💰 Costos y financiamiento":
        await update.message.reply_text("Aquí te explico los costos promedio...")
    elif texto == "💬 Quiero hablar con alguien":
        await update.message.reply_text("Déjame tu número o correo y alguien te contactará.")
    elif texto == "🛂 Quiero sacar visa":
        await update.message.reply_text("Aquí están los pasos para tramitar la visa.")
    elif texto == "🗺️ Navega los procesos paso a paso":
        await update.message.reply_text("Te muestro los pasos organizados...")
    elif texto == "🔙 Salir del menú":
        await update.message.reply_text("Menú cerrado. Usa /start para volver a abrirlo.")
    else:
        await update.message.reply_text("No entendí eso. Usa el menú o escribe /start.")


# 🚀 Función main
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, manejar_mensaje))

    print("🤖 Bot activo. Esperando mensajes...")
    app.run_polling()


if __name__ == "__main__":
    main()
