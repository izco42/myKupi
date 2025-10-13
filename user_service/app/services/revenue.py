from datetime import datetime, timedelta, timezone
from sqlalchemy.orm import Session
from models.coupon import Coupon
from models.metrics import ClusterMetrics
from models.ticket import Ticket
from models.revenue import RevenueMetric

def calculate_revenue_metrics(db: Session):
    """
    Calcula el dinero extra gastado por cada cliente que usó al menos un cupón
    en la ventana de expiración del último cluster registrado.

    La columna 'diferencia' representa el dinero extra real respecto al ticket promedio histórico.
    """
    now = datetime.now(timezone.utc)

    # Tomar el expiration_days del registro más reciente
    cluster_record = db.query(ClusterMetrics).order_by(ClusterMetrics.id.desc()).first()
    if not cluster_record:
        return []

    expiration_days = cluster_record.expiration_days
    window_start = now - timedelta(days=expiration_days)

    # Usuarios que usaron al menos un cupón en la ventana

    codes_with_coupons = db.query(Coupon.customer_code).filter(
        Coupon.used_at != None,
        Coupon.used_at >= window_start,
        Coupon.used_at <= now
    ).distinct().all()

    #codes = [c[0] for c in codes_with_coupons]
    codes = {c[0] for c in codes_with_coupons}

    results = []

    for customer_code in codes:
        # Cluster del usuario
        cluster_data = db.query(ClusterMetrics).filter(
            ClusterMetrics.customer_code == customer_code
        ).order_by(ClusterMetrics.id.desc()).first()
        if not cluster_data:
            continue

        ticket_base_promedio = cluster_data.cluster_t30_mean

        # Tickets reales en la ventana
        tickets = db.query(Ticket).filter(
            Ticket.customer_code == customer_code,
            Ticket.created_at >= window_start,
            Ticket.created_at <= now
        ).all()

        # Calcular dinero extra
        gasto_real = sum(t.total for t in tickets)
        fN = len(tickets)
        dinero_extra = gasto_real - (fN * ticket_base_promedio)

        # Guardar métrica
        metric = RevenueMetric(
            customer_code=customer_code,
            cluster=cluster_data.cluster,
            ticket_base_promedio=ticket_base_promedio,
            gasto_real=gasto_real,
            diferencia=dinero_extra,
            fN=fN,
            periodo_inicio=window_start,
            periodo_fin=now
        )
        db.add(metric)
        results.append(metric)

    db.commit()
    return results

def get_revenue_metrics(db: Session):
    try:
        records = db.query(RevenueMetric).all()
        return records
    except Exception as e:
        raise ValueError(f"Database error: {str(e)}")
    
def get_total_net_gain(db: Session):
    try:
        total = db.query(RevenueMetric.diferencia).all()
        suma = sum([d[0] for d in total if d[0] is not None])
        return suma
    except Exception as e:
        raise ValueError(f"Database error: {str(e)}")
    
def get_last_n_windows(db: Session, n: int = 38):
    """
    Retorna las últimas n ventanas (por periodo_inicio), sumando la ganancia neta de cada ventana.
    Cada ventana es un periodo_inicio distinto, y se suma la diferencia de todos los registros de esa ventana.
    """
    try:
        # Agrupar por periodo_inicio y sumar diferencia
        from sqlalchemy import func
        query = (
            db.query(
                RevenueMetric.periodo_inicio.label('date'),
                func.sum(RevenueMetric.diferencia).label('value')
            )
            .group_by(RevenueMetric.periodo_inicio)
            .order_by(RevenueMetric.periodo_inicio.desc())
            .limit(n)
        )
        results = query.all()
        # Devolver en orden cronológico ascendente
        return [
            {"date": r.date.isoformat(), "value": float(r.value) if r.value is not None else 0}
            for r in reversed(results)
        ]
    except Exception as e:
        raise ValueError(f"Database error: {str(e)}")
