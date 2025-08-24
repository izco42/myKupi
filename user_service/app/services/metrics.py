from sqlalchemy.orm import Session
from datetime import datetime, timedelta, timezone

def get_customer_metrics(db: Session, days: int = 30):
    """
    Devuelve un diccionario con las métricas recency, fN, mN, tN para cada cliente activo.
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
            Ticket.phone == user.phone,
            Ticket.created_at >= window_start
        ).all()
        # Última compra (recency)
        last_ticket = db.query(Ticket).filter(Ticket.phone == user.phone).order_by(Ticket.created_at.desc()).first()
        if last_ticket:
            last_dt = last_ticket.created_at
            if last_dt.tzinfo is None:
                last_dt = last_dt.replace(tzinfo=timezone.utc)
            recency = (now - last_dt).days
        else:
            recency = None
        fN = len(tickets)
        mN = sum(t.total for t in tickets)
        tN = mN / fN if fN > 0 else 0
        result[user.phone] = {
            "recency": recency,
            f"f{days}": fN,
            f"m{days}": mN,
            f"t{days}": tN
        }
        
    return result

