from models.user import User
from sqlalchemy.orm import Session

def get_user_by_telegram_id(telegram_id: str, db: Session):
    try:
        return db.query(User).filter(User.telegram_id == telegram_id).first()
    except Exception as e:
        db.rollback()
        raise ("Error retrieving user by telegram_id:" + str(e))

def create_user(customer_code: str, full_name: str, telegram_id: str, db: Session):
    user = User(customer_code=customer_code, full_name=full_name, telegram_id=telegram_id)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_user_by_customer_code(customer_code: str, db: Session):
    try:
        return db.query(User).filter(User.customer_code == customer_code).first()
    except Exception as e:
        db.rollback()
        raise ("Error retrieving user:" + str(e))

def deactivate_user(customer_code: str, db: Session):
    try:
        user = db.query(User).filter(User.customer_code == customer_code, User.is_active == True).first()
        if user:
            user.is_active = False
            db.commit()
            db.refresh(user)
        return user
    except Exception as e:
        db.rollback()
        raise ("Error invalidating user:" + str(e))
    
def activate_user(customer_code: str, db: Session):
    try:
        user = db.query(User).filter(User.customer_code == customer_code , User.is_active == False).first()
        if user:
            user.is_active = True
            db.commit()
            db.refresh(user)
        return user
    except Exception as e:
        db.rollback()
        raise ("Error validating user:" + str(e))

def get_all_users(db: Session):
    try:
        return db.query(User).all()
    except Exception as e:
        db.rollback()
        raise ("Error retrieving users:" + str(e))
    