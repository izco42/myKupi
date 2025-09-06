from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.db import get_db
from services.revenue import calculate_revenue_metrics, get_revenue_metrics, get_total_net_gain, get_last_n_windows
from fastapi import HTTPException

router = APIRouter()

@router.post("/calculate")
def calculate_revenue(db: Session = Depends(get_db)):
    try:
        revenue_data = calculate_revenue_metrics(db)
        return {"status": "success", "data": revenue_data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/revenue-metrics")
def read_revenue_metrics(db: Session = Depends(get_db)):
    try:
        records = get_revenue_metrics(db)
        return records
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/net-gain")
def get_net_gain(db: Session = Depends(get_db)):
    try:
        total = get_total_net_gain(db)
        return {"status": "success", "net_gain": total}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/revenue-windows")
def get_revenue_windows(n: int = 38, db: Session = Depends(get_db)):
    """
    Devuelve las últimas n ventanas de revenue, cada una con su fecha de inicio y suma de ganancia neta.
    """
    try:
        data = get_last_n_windows(db, n)
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))