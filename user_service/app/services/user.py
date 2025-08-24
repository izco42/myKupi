from models.user import User
from sqlalchemy.orm import Session
from datetime import datetime, timedelta, timezone

def create_user(phone: str, full_name: str, db: Session):
    user = User(phone=phone, full_name=full_name)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user



