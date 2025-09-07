from sqlalchemy.orm import Session
from datetime import datetime, timedelta, timezone

def get_customer_metrics(db: Session, days: int = 30):
    """
    Devuelve un diccionario con las métricas recency, fN, mN, tN para cada cliente activo.
    Este calcula en una ventana de 'days' días , la cantidad de compras (fN), el monto total gastado (mN)
    y el ticket promedio (tN). Recency es la cantidad de días desde la última compra.
    1. Recency: Días desde la última compra.
    2. fN: Número de compras en los últimos 'days' días.
    3. mN: Monto total gastado en los últimos 'days' días.
    4. tN: Ticket promedio (mN/fN) en los últimos 'days' días.
    Solo se consideran clientes activos (is_active=True).
    """
    from models.user import User
    from models.ticket import Ticket
    now = datetime.now(timezone.utc)
    window_start = now - timedelta(days=days)
    # Query para cada usuario activo
    users = db.query(User).filter(User.is_active == True).all()
    result = {}
    for user in users:
        # Tickets en la ventana
        tickets = db.query(Ticket).filter(
            Ticket.customer_code == user.customer_code,
            Ticket.created_at >= window_start
        ).all()
        # Última compra (recency)
        last_ticket = db.query(Ticket).filter(Ticket.customer_code == user.customer_code).order_by(Ticket.created_at.desc()).first()
        if last_ticket:
            last_dt = last_ticket.created_at
            if last_dt.tzinfo is None:
                last_dt = last_dt.replace(tzinfo=timezone.utc)
            recency = (now - last_dt).days
        else:
            continue
        fN = len(tickets)
        mN = sum(t.total for t in tickets)
        tN = mN / fN if fN > 0 else 0
        result[user.customer_code] = {
            "recency": recency,
            f"f{days}": fN,
            f"m{days}": mN,
            f"t{days}": tN
        }
    return result

"""
El payload recibido en el endpoint POST es de la forma:
users = [
    UserCluster(user_id='3323802600', cluster=0),
    UserCluster(user_id='3323802646', cluster=1)
]
cluster_t30_means = {0: 14.25, 1: 127.75}
number_of_coupons = 3
expiration_days = 4
percentage_off = 0.4
incentive_percentage = 0.8
"""

def save_cluster_metrics(db: Session, cluster_metrics: dict):
    from models.metrics import ClusterMetrics

    users = cluster_metrics["users"]
    cluster_t30_means = cluster_metrics["cluster_t30_means"]
    number_of_coupons = cluster_metrics["number_of_coupons"]
    expiration_days = cluster_metrics["expiration_days"]
    percentage_off = cluster_metrics["percentage_off"]
    incentive_percentage = cluster_metrics["incentive_percentage"]

    for user in users:
        customer_code = user["user_id"]
        cluster = user["cluster"]
        cluster_t30_mean = cluster_t30_means.get(cluster, 0.0)

        record = ClusterMetrics(
            customer_code=customer_code,
            cluster=cluster,
            cluster_t30_mean=cluster_t30_mean,
            number_of_coupons=number_of_coupons,
            expiration_days=expiration_days,
            percentage_off=percentage_off,
            incentive_percentage=incentive_percentage
        )

        db.add(record)
    db.commit()

def delete_all_cluster_metrics(db: Session):
    from models.metrics import ClusterMetrics
    try:
        deleted = db.query(ClusterMetrics).delete()
        db.commit()
        print(f"Deleted {deleted} cluster metrics records.")
    except Exception as e:
        db.rollback()
        print(f"Error deleting cluster metrics: {e}")

def get_all_cluster_metrics(db: Session):
    from models.metrics import ClusterMetrics
    try:
        records = db.query(ClusterMetrics).all()
        return records
    except Exception as e:
        raise ValueError(f"Database error: {str(e)}")
    