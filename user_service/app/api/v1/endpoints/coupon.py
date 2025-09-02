from fastapi import APIRouter, HTTPException, Depends
from schemas.coupon import CouponRedemptionPayload 
from services.coupon import redeem_coupon , undo_redeem_coupon
from core.db import get_db
from sqlalchemy.orm import Session

router = APIRouter()

@router.post("/coupon")
async def redeem_coupon_endpoint(payload: CouponRedemptionPayload, db: Session = Depends(get_db)):
    try:
        message = redeem_coupon(db, payload.code, payload.phone)
        return {"message": message}
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/coupon/undo")
async def undo_redeem_coupon_endpoint(payload: CouponRedemptionPayload, db: Session = Depends(get_db)):
    try:
        message = undo_redeem_coupon(db, payload.code, payload.phone)
        return {"message": message}
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
