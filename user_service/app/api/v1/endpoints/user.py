from fastapi import APIRouter, HTTPException, Form, Depends
from sqlalchemy.orm import Session
from schemas.user import UserResponse
from services.user import create_user
from core.db import get_db

router = APIRouter()

@router.post("/user", response_model=UserResponse)
async def read_ticket(phone: str = Form(...), full_name: str = Form(...), db: Session = Depends(get_db)):
    phone_clean = phone.strip()
    if not phone_clean.isdigit() or len(phone_clean) != 10:
        raise HTTPException(status_code=400, detail="Phone number must be exactly 10 digits, no spaces or other characters.")
    if not full_name.strip():
        raise HTTPException(status_code=400, detail="Full name cannot be blank.")
    try:
        user = create_user(phone_clean, full_name.strip(), db)
    except Exception as e:
        db.rollback()
        if "UNIQUE constraint failed: users.phone" in str(e):
            raise HTTPException(status_code=400, detail="Phone number already registered.")
        raise HTTPException(status_code=400, detail=f"Database error: {str(e)}")
    userResponse = UserResponse(received_phone=user.phone, full_name=user.phone)
    print(userResponse)
    return userResponse




