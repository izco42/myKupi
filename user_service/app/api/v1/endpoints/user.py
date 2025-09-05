from fastapi import APIRouter, HTTPException, Form, Depends
from sqlalchemy.orm import Session
from schemas.user import UserResponse , GetUserRequest
from services.user import create_user , get_user_by_phone, get_all_users , deactivate_user, activate_user
from core.db import get_db

router = APIRouter()

@router.post("/user", response_model=UserResponse)
async def read_ticket(phone: str = Form(...), full_name: str = Form(...), telegram_id: str = Form(None), db: Session = Depends(get_db)):
    phone_clean = phone.strip()
    if not phone_clean.isdigit() or len(phone_clean) != 10:
        raise HTTPException(status_code=400, detail="Phone number must be exactly 10 digits, no spaces or other characters.")
    if not full_name.strip():
        raise HTTPException(status_code=400, detail="Full name cannot be blank.")
    try:
        user = create_user(phone_clean, full_name.strip(), telegram_id, db)
    except Exception as e:
        db.rollback()
        error_str = str(e)
        if ("UNIQUE constraint failed: users.phone" in error_str) or ("UNIQUE constraint failed: users.telegram_id" in error_str):
            raise HTTPException(status_code=400, detail="Todo en orden, ya estas registrado .")
        raise HTTPException(status_code=400, detail=f"Database error: {error_str}")
    userResponse = UserResponse(received_phone=user.phone, full_name=user.full_name)
    print(userResponse)
    return userResponse


@router.post("/user/get-by-phone", response_model=UserResponse)
async def get_user(data : GetUserRequest, db: Session = Depends(get_db)):
    phone_clean = data.phone.strip()
    if not phone_clean.isdigit() or len(phone_clean) != 10:
        raise HTTPException(status_code=400, detail="Phone number must be exactly 10 digits, no spaces or other characters.")
    try:
        from services.user import get_user_by_phone
        user = get_user_by_phone(phone_clean, db)
        if not user:
            raise HTTPException(status_code=404, detail="User not found.")
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    userResponse = UserResponse(received_phone=user.phone, full_name=user.full_name)
    print(userResponse)
    return userResponse

@router.get("/users")
async def get_all_users(db: Session = Depends(get_db)):
    try:
        from services.user import get_all_users
        users = get_all_users(db)
        return users
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")  

@router.post("/user/deactivate", response_model=UserResponse)
async def deactivate_user_endpoint(data : GetUserRequest, db: Session = Depends(get_db)):
    phone_clean = data.phone.strip()
    if not phone_clean.isdigit() or len(phone_clean) != 10:
        raise HTTPException(status_code=400, detail="Phone number must be exactly 10 digits, no spaces or other characters.")
    try:
        user = deactivate_user(phone_clean, db)
        if not user:
            raise HTTPException(status_code=404, detail="User not found.")
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    userResponse = UserResponse(received_phone=user.phone, full_name=user.full_name)
    print(userResponse)
    return userResponse

@router.post("/user/activate", response_model=UserResponse)
async def activate_user_endpoint(data : GetUserRequest, db: Session = Depends(get_db)):
    phone_clean = data.phone.strip()
    if not phone_clean.isdigit() or len(phone_clean) != 10:
        raise HTTPException(status_code=400, detail="Phone number must be exactly 10 digits, no spaces or other characters.")
    try:
        user = activate_user(phone_clean, db)
        if not user:
            raise HTTPException(status_code=404, detail="User not found.")
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    userResponse = UserResponse(received_phone=user.phone, full_name=user.full_name)
    print(userResponse)
    return userResponse

  
    





