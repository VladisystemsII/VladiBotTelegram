# bot.py
import os
BOT_TOKEN = os.environ.get("BOT_TOKEN")

if not BOT_TOKEN:
    print("❌ BOT_TOKEN no encontrado. Verifica las variables de entorno.")
    exit()
    
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, MessageHandler,
    filters, ConversationHandler, ContextTypes
)

from telegram import ReplyKeyboardMarkup
from dotenv import load_dotenv
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")

MENU, ATENCION = range(2)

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

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "¡Hola! 👋 Bienvenido a *Visa Idiomas Global*.\n\n"
        "¿En qué te puedo ayudar hoy?",
        reply_markup=obtener_menu_principal(),
        parse_mode="Markdown",
    )
    return MENU

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    opcion = update.message.text

    if opcion == "🧑‍🎓 Estudiar en el exterior":
        await update.message.reply_text(
            "Ofrecemos acompañamiento para estudiar *idiomas, carreras técnicas o profesionales* "
            "en países como Canadá, Australia, Alemania, Irlanda y más. 🌍\n\n"
            "No vendemos paquetes turísticos ni boletos. Solo asesoría educativa real.",
            parse_mode="Markdown"
        )
    elif opcion == "📍 Requisitos por país":
        await update.message.reply_text(
            "📌 Cada país tiene requisitos distintos.\n\n"
            "Por ejemplo:\n"
            "- *Canadá:* nivel de inglés, solvencia económica, carta de aceptación.\n"
            "- *Alemania:* prueba de idioma, admisión universitaria, seguro médico.\n\n"
            "¿Tienes algún país en mente?",
            parse_mode="Markdown"
        )
    elif opcion == "💰 Costos y financiamiento":
        await update.message.reply_text(
            "💳 Nuestros programas pueden financiarse de distintas maneras.\n\n"
            "- Algunas escuelas permiten pagos parciales.\n"
            "- Puedes aplicar a becas o presentar un garante.\n\n"
            "Cada caso es único, pero te ayudamos a encontrar el mejor camino.",
            parse_mode="Markdown"
        )
    elif opcion == "💬 Quiero hablar con alguien":
        await update.message.reply_text(
            "¡Perfecto! 💬\n\n"
            "Escríbeme directamente y con gusto te atiendo personalmente para orientarte según tu perfil, país y presupuesto.",
        )
        return ATENCION
    elif opcion == "🔙 Salir del menú":
        await update.message.reply_text("Has salido del menú. Cuando quieras volver, escribe /start.")
        return ConversationHandler.END
    else:
        await update.message.reply_text("No entendí esa opción. Usa el menú.")
    return MENU

async def atencion(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Gracias. Estoy atento a tu mensaje.")
    return ConversationHandler.END

def main():
    if not BOT_TOKEN:
        print("❌ Error: No se encontró BOT_TOKEN en el archivo .env")
        return

    app = Application.builder().token(BOT_TOKEN).build()

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            MENU: [MessageHandler(filters.TEXT & ~filters.COMMAND, menu)],
            ATENCION: [MessageHandler(filters.TEXT & ~filters.COMMAND, atencion)],
        },
        fallbacks=[CommandHandler("start", start)],
    )

    app.add_handler(conv_handler)
    print("✅ Bot iniciado... Tigre ON 🔥")
    app.run_polling()

if __name__ == "__main__":
    main()