from services.metrics import get_customer_metrics , save_cluster_metrics , delete_all_cluster_metrics , get_all_cluster_metrics
from services.coupon import create_coupon, invalidate_all_coupons , send_coupon_via_telegram , delete_invalid_coupons
from schemas.metrics import MetricsPayload
from fastapi import APIRouter, HTTPException, Depends
from core.db import get_db
from sqlalchemy.orm import Session

router = APIRouter()
@router.get("/metrics", response_model=dict)
async def metrics(days: int = 30, db: Session = Depends(get_db)):
    """
    Endpoint to get customer metrics for the last 'days' days.
    Returns a dictionary with recency, fN, mN, tN for each active customer.
    """
    if days <= 0:
        raise HTTPException(status_code=400, detail="Days must be a positive integer.")
    try:
        metrics = get_customer_metrics(db, days)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving metrics: {str(e)}")
    
    return metrics

@router.post("/metrics", response_model=dict)
async def post_metrics(payload: MetricsPayload , db: Session = Depends(get_db)):

    #liberamos metricas actuales
    try:
        delete_all_cluster_metrics(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting existing cluster metrics: {str(e)}")

    #guardamos las metricas del nuevo payload
    try:
        save_cluster_metrics(db, payload.dict())
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving cluster metrics: {str(e)}")

    #invalidamos todos los cupones actuales
    try:
        invalidate_all_coupons(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error invalidating existing coupons: {str(e)}")
    

    # #borramos los cupones invalidos
    # try:
    #     delete_invalid_coupons(db)
    # except Exception as e:
    #     raise HTTPException(status_code=500, detail=f"Error deleting invalid coupons: {str(e)}")

    #creamos los nuevos cupones
    try:
        create_coupon(db, payload.dict())
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating coupons: {str(e)}")

    #enviamos los cupones via telegram
    try:
        send_coupon_via_telegram(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error sending coupons via Telegram: {str(e)}")

    return {"status": "success", "message": "Payload received and processed."}



@router.get("/metrics/cluster")
async def get_cluster_metrics(db: Session = Depends(get_db)):
    """
    Endpoint to get all cluster metrics.
    Returns a list of all cluster metrics records.
    """
    try:
        records = get_all_cluster_metrics(db)
        return records
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving cluster metrics: {str(e)}")




