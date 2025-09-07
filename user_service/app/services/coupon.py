from sqlalchemy.orm import Session
from models.coupon import Coupon
from models.user import User
from datetime import datetime, timedelta, timezone
import os
import requests
import uuid
import qrcode
from io import BytesIO

"""
data recibida es de la forma:
Creating coupon with data: 
{'users': [{'user_id': '3323802600', 'cluster': 1}, 
{'user_id': '3323802602', 'cluster': 0}, 
{'user_id': '3323802604', 'cluster': 0}],
'cluster_t30_means': {0: 16.374999999999993, 1: 304.0}, 
'number_of_coupons': 3, 'expiration_days': 4, 'percentage_off': 0.4, 'incentive_percentage': 0.8}
"""

def create_coupon(db: Session, coupon_data: dict):
    print("Creating coupon with data:", coupon_data)
    users = coupon_data["users"]
    cluster_t30_means = coupon_data["cluster_t30_means"]
    number_of_coupons = coupon_data["number_of_coupons"]
    expiration_days = coupon_data["expiration_days"]
    percentage_off = coupon_data["percentage_off"]
    incentive_percentage = coupon_data["incentive_percentage"]

    exp_d = datetime.now(timezone.utc).date() + timedelta(days=expiration_days)


    for user in users:
        customer_code = user["user_id"]
        cluster = user["cluster"]
        cluster_t30_mean = cluster_t30_means.get(cluster, 0.0)

        print(f"exp_d: {exp_d}")
        for _ in range(number_of_coupons):
            coupon = Coupon(
                code = uuid.uuid4().hex[:6],  
                customer_code=customer_code,
                expiration_date=exp_d,
                percentage_off=percentage_off,
                is_valid=True,
                incentive_percentage=incentive_percentage,
                amount =cluster_t30_mean * (1 + incentive_percentage)
            )
            print(f"Creating coupon: {coupon.code} for customer_code: {customer_code} with amount: {coupon.amount}")
            db.add(coupon)

    db.commit()

def invalidate_all_coupons(db: Session):
    try:
        updated_rows = db.query(Coupon).filter(Coupon.is_valid == True).update({"is_valid": False, "updated_at": datetime.now(timezone.utc)})
        db.commit()
        print(f"Invalidated {updated_rows} coupons.")
    except Exception as e:
        db.rollback()
        print(f"Error invalidating coupons: {e}")

def delete_invalid_coupons(db: Session):
    try:
        deleted_rows = db.query(Coupon).filter(Coupon.is_valid == False).delete()
        db.commit()
        print(f"Deleted {deleted_rows} invalid coupons.")
    except Exception as e:
        db.rollback()
        print(f"Error deleting invalid coupons: {e}")

def send_coupon_via_telegram(db: Session):
    TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    if not TOKEN:
        print("No se encontró TELEGRAM_BOT_TOKEN en las variables de entorno.")
        return
    # Recupera todos los cupones válidos y no usados

    coupons = db.query(Coupon).filter(Coupon.is_valid == True, Coupon.used_at == None).all()
    for coupon in coupons:
        # Busca el usuario por customer_code
        user = db.query(User).filter(User.customer_code == coupon.customer_code).first()
        if not user or not user.telegram_id:
            print(f"Usuario con código {coupon.customer_code} no tiene telegram_id registrado.")
            continue

        message = (
            f"🎁 ¡Tienes un nuevo cupón!\n"
            f"🔑 Código: {coupon.code}\n"
            f"🎟️ Obtén un {int(coupon.percentage_off * 100)}% de descuento si tu compra supera ${coupon.amount:.2f}\n"
            f"📅 Válido hasta: {coupon.expiration_date}\n\n"
            f"Usa el código o escanea el qr en tu próxima compra antes de la fecha de expiración."
        )

        # Genera la imagen QR con el código del cupón
        qr_obj = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10, 
            border=4,
        )
        qr_obj.add_data(coupon.code)
        qr_obj.make(fit=True)
        img = qr_obj.make_image(fill_color="#1E90FF", back_color="white")  # Verde moderno
        qr_bytes = BytesIO()
        img.save(qr_bytes, format='PNG')
        qr_bytes.seek(0)
        # qr_bytes ahora contiene la imagen lista para enviar por Telegram

        # Enviar la imagen QR junto con el mensaje usando sendPhoto
        photo_url = f"https://api.telegram.org/bot{TOKEN}/sendPhoto"
        photo_payload = {
            "chat_id": user.telegram_id,
            "caption": message
        }
        files = {"photo": (f"coupon_{coupon.code}.png", qr_bytes, "image/png")}
        try:
            response = requests.post(photo_url, data=photo_payload, files=files, timeout=5)
            if response.status_code == 200:
                print(f"Mensaje y QR enviados a {user.full_name} ({user.customer_code})")
            else:
                print(f"Error enviando QR a {user.customer_code}: {response.text}")
        except Exception as e:
            print(f"Excepción enviando QR a {user.customer_code}: {e}")

def redeem_coupon(db: Session, code: str):
    coupon = db.query(Coupon).filter(Coupon.code == code).first()
    if not coupon:
        raise ValueError("Cupón no encontrado.")
    if not coupon.is_valid:
        raise ValueError("Cupón no es válido.")

    try:
        coupon.is_valid = False
        coupon.used_at = datetime.now(timezone.utc)
        coupon.updated_at = datetime.now(timezone.utc)
        db.commit()
        return "Cupón ha sido usado exitosamente."
    except Exception as e:
        db.rollback()
        raise ValueError(f"Error al utilizar el cupón: {e}")

def undo_redeem_coupon(db: Session, code: str):
    coupon = db.query(Coupon).filter(Coupon.code == code).first()
    if not coupon:
        raise ValueError("Cupón no encontrado.")
    if coupon.used_at is None:
        raise ValueError("Cupón no ha sido usado aún.")

    try:
        coupon.is_valid = True
        coupon.used_at = None
        coupon.updated_at = datetime.now(timezone.utc)
        db.commit()
        return "Cupón ha sido restaurado a válido."
    except Exception as e:
        db.rollback()
        raise ValueError(f"Error al restaurar el cupón: {e}")


def get_coupon(db: Session, code: str):
    try:
        coupon = db.query(Coupon).filter(Coupon.code == code).first()
        return coupon
    except Exception as e:
        raise ValueError(f"Error al obtener el cupón: {e}")


def get_all_coupons(db: Session):
    try:
        coupons = db.query(Coupon).all()
        return coupons
    except Exception as e:
        raise ValueError(f"Error al obtener los cupones: {e}")
    