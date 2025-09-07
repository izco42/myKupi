import os
import logging
import requests
import uuid
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from telegram import ReplyKeyboardMarkup

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

logger = logging.getLogger(__name__)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update, context):
    user = update.effective_user
    logger.info(f"Recibido /start de {user.id} ({user.full_name})")
    # Generar customer_code de 5 caracteres hex usando uuid4 (pero no mostrarlo aún)
    customer_code = uuid.uuid4().hex[:5]
    context.user_data['customer_code'] = customer_code
    context.user_data['telegram_id'] = user.id
    # Menú principal
    keyboard = [["/codigo"]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=False)
    await update.message.reply_text(
        "👋 ¡Hola! Para completar tu registro, por favor escribe tu nombre completo 📝:\n\nSi ya estás registrado y quieres consultar tu código, usa el comando /codigo.",
        reply_markup=reply_markup)


async def name_handler(update, context):
    # Si ya tenemos el customer_code, tomamos el nombre
    if 'customer_code' in context.user_data:
        full_name = update.message.text.strip()
        customer_code = context.user_data['customer_code']
        telegram_id = context.user_data['telegram_id']

        logger.info(f"Registrando usuario: {full_name}, Código: {customer_code}, Telegram ID: {telegram_id}")

        # Enviar datos al endpoint
        try:
            response = requests.post(
                "http://user_service:8000/users/user", 
                data={
                    "customer_code": customer_code,
                    "full_name": full_name,
                    "telegram_id": telegram_id
                },
                timeout=5
            )
            if response.status_code == 200:
                await update.message.reply_text(f"🎉 ¡Gracias {full_name}! Te has registrado correctamente. ✅\n\nTu código de cliente es: {customer_code}\n\nRecuerda registrar tus tickets al comprar para recibir beneficios exclusivos.")
            else:
                logger.error(f"Error al registrar usuario: {response.status_code} - {response.text}")
                await update.message.reply_text(f"(e): {response.json().get('detail', 'Error desconocido')}")
        except Exception as e:
            await update.message.reply_text(f"🚫 No se pudo conectar al servicio de registro: {str(e)}")
        context.user_data.clear()
    else:
        await update.message.reply_text("⚠️ Primero inicia con /start para obtener tu código de cliente.")

async def codigo_handler(update, context):
    user = update.effective_user
    telegram_id = user.id
    try:
        response = requests.post(
            "http://user_service:8000/users/user/get-by-telegram-id",
            json={"telegram_id": str(telegram_id)},
            timeout=5
        )
        if response.status_code == 200:
            data = response.json()
            customer_code = data.get("customer_code")
            if customer_code:
                await update.message.reply_text(f"Tu código de cliente es: {customer_code}")
            else:
                await update.message.reply_text("No se encontró tu código de cliente. ¿Estás registrado?")
        else:
            await update.message.reply_text(f"No se pudo obtener tu código: {response.json().get('detail', 'Error desconocido')}")
    except Exception as e:
        await update.message.reply_text(f"🚫 No se pudo conectar al servicio: {str(e)}")


def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("codigo", codigo_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, name_handler))
    logger.info("Bot iniciado. Esperando mensajes...")
    app.run_polling()

if __name__ == "__main__":
    main()


