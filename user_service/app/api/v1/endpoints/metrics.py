from services.metrics import get_customer_metrics , save_cluster_metrics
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

    print("Received payload for coupon sending:")
    print(payload)
    
    try:
        save_cluster_metrics(db, payload.dict())
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving cluster metrics: {str(e)}")
    

    return {"status": "success", "message": "Payload received and processed."}






