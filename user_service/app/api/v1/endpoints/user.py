from fastapi import APIRouter, HTTPException, Form, Depends
from sqlalchemy.orm import Session
from schemas.user import UserResponse , GetUserRequest , GetUserByTelegramIdRequest
from services.user import create_user , get_user_by_customer_code, get_user_by_telegram_id, get_all_users , deactivate_user, activate_user
from pydantic import BaseModel
from core.db import get_db

router = APIRouter()

@router.post("/user", response_model=UserResponse)
async def read_ticket(customer_code: str = Form(...), full_name: str = Form(...), telegram_id: str = Form(None), db: Session = Depends(get_db)):
    code_clean = customer_code.strip()
    if not code_clean:
        raise HTTPException(status_code=400, detail="Customer code is required.")
    if not full_name.strip():
        raise HTTPException(status_code=400, detail="Full name cannot be blank.")
    try:
        user = create_user(code_clean, full_name.strip(), telegram_id, db)
    except Exception as e:
        db.rollback()
        error_str = str(e)
        if ("UNIQUE constraint failed: users.customer_code" in error_str) or ("UNIQUE constraint failed: users.telegram_id" in error_str):
            raise HTTPException(status_code=400, detail="Todo en orden, ya estas registrado .")
        raise HTTPException(status_code=400, detail=f"Database error: {error_str}")
    userResponse = UserResponse(customer_code=user.customer_code, full_name=user.full_name)
    print(userResponse)
    return userResponse



@router.post("/user/get-by-code", response_model=UserResponse)
async def get_user(data : GetUserRequest, db: Session = Depends(get_db)):
    code_clean = data.customer_code.strip()
    if not code_clean:
        raise HTTPException(status_code=400, detail="Customer code is required.")
    try:
        user = get_user_by_customer_code(code_clean, db)
        if not user:
            raise HTTPException(status_code=404, detail="User not found.")
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    userResponse = UserResponse(customer_code=user.customer_code, full_name=user.full_name)
    print(userResponse)
    return userResponse

@router.get("/users")
async def get_all_users_endpoint(db: Session = Depends(get_db)):
    try:
        users = get_all_users(db)
        return users
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")  


@router.post("/user/deactivate", response_model=UserResponse)
async def deactivate_user_endpoint(data : GetUserRequest, db: Session = Depends(get_db)):
    code_clean = data.customer_code.strip()
    if not code_clean:
        raise HTTPException(status_code=400, detail="Customer code is required.")
    try:
        user = deactivate_user(code_clean, db)
        if not user:
            raise HTTPException(status_code=404, detail="User not found.")
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    userResponse = UserResponse(customer_code=user.customer_code, full_name=user.full_name)
    print(userResponse)
    return userResponse


@router.post("/user/activate", response_model=UserResponse)
async def activate_user_endpoint(data : GetUserRequest, db: Session = Depends(get_db)):
    code_clean = data.customer_code.strip()
    if not code_clean:
        raise HTTPException(status_code=400, detail="Customer code is required.")
    try:
        user = activate_user(code_clean, db)
        if not user:
            raise HTTPException(status_code=404, detail="User not found.")
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    userResponse = UserResponse(customer_code=user.customer_code, full_name=user.full_name)
    print(userResponse)
    return userResponse

@router.post("/user/get-by-telegram-id", response_model=UserResponse)
async def get_user_by_telegram_id_endpoint(data: GetUserByTelegramIdRequest, db: Session = Depends(get_db)):
    telegram_id = str(data.telegram_id).strip()
    if not telegram_id:
        raise HTTPException(status_code=400, detail="Telegram ID is required.")
    try:
        user = get_user_by_telegram_id(telegram_id, db)
        if not user:
            raise HTTPException(status_code=404, detail="User not found.")
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    userResponse = UserResponse(customer_code=user.customer_code, full_name=user.full_name)
    print(userResponse)
    return userResponse
    


