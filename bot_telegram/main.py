import os
import logging
import requests
from telegram.ext import Application, CommandHandler, MessageHandler, filters

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

logger = logging.getLogger(__name__)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update, context):
    user = update.effective_user
    logger.info(f"Recibido /start de {user.id} ({user.full_name})")
    # Mostrar botón para compartir número
    keyboard = [
        [
            {
                "text": "Compartir número",
                "request_contact": True
            }
        ]
    ]
    reply_markup = {
        "keyboard": keyboard,
        "one_time_keyboard": True,
        "resize_keyboard": True
    }
    await update.message.reply_text(
            "👋 ¡Hola! Por favor comparte tu número de teléfono usando el botón 📱:",
            reply_markup=reply_markup)

async def contact_handler(update, context):
    user = update.effective_user
    contact = update.message.contact
    if contact and contact.phone_number:
        phone = contact.phone_number
        
        # Eliminar prefijo 52 si está presente y el número tiene 12 dígitos
        if phone.startswith('52') and len(phone) == 12:
            phone = phone[2:]

        context.user_data['phone'] = phone
        context.user_data['telegram_id'] = user.id
        await update.message.reply_text("✅ ¡Número recibido! Ahora escribe tu nombre completo 📝:")
    else:
        await update.message.reply_text("⚠️ Por favor comparte tu número usando el botón 📱.")

async def name_handler(update, context):
    # Si ya tenemos el número, tomamos el nombre
    if 'phone' in context.user_data:
        full_name = update.message.text.strip()
        phone = context.user_data['phone']
        telegram_id = context.user_data['telegram_id']

        logger.info(f"Registrando usuario: {full_name}, Tel: {phone}, Telegram ID: {telegram_id}")

        # Enviar datos al endpoint
        try:
            response = requests.post(
                "http://user_service:8000/users/user", 
                data={
                    "phone": phone,
                    "full_name": full_name,
                    "telegram_id": telegram_id
                },
                timeout=5
            )
            if response.status_code == 200:
                    await update.message.reply_text(f"🎉 ¡Gracias {full_name}! Te has registrado correctamente. ✅")
            else:
                logger.error(f"Error al registrar usuario: {response.status_code} - {response.text}")
                await update.message.reply_text(f"(e): {response.json().get('detail', 'Error desconocido')}")
        except Exception as e:
                await update.message.reply_text(f"🚫 No se pudo conectar al servicio de registro: {str(e)}")
        context.user_data.clear()
    else:
            await update.message.reply_text("⚠️ Primero comparte tu número usando el botón 📱.")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.CONTACT, contact_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, name_handler))
    logger.info("Bot iniciado. Esperando mensajes...")
    app.run_polling()

if __name__ == "__main__":
    main()


