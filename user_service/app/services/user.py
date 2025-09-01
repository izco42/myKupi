from models.user import User
from sqlalchemy.orm import Session
from datetime import datetime, timedelta, timezone

def create_user(phone: str, full_name: str, telegram_id: str, db: Session):
    user = User(phone=phone, full_name=full_name, telegram_id=telegram_id)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user



