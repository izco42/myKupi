import os
import logging
from telegram.ext import Application, CommandHandler

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

logger = logging.getLogger(__name__)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update, context):
    user = update.effective_user
    logger.info(f"Recibido /start de {user.id} ({user.full_name})")
    await update.message.reply_text("¡Hola! Ya estás registrado ✅")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    logger.info("Bot iniciado. Esperando mensajes...")
    app.run_polling()

if __name__ == "__main__":
    main()


# Redirigir los datos del registro al endpoint de user_service
# dentro de user_service enviamos los cupones via telegram (aqui no es necesario pooling)

