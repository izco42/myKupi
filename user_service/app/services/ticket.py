from models.ticket import Ticket
from models.user import User
from sqlalchemy.orm import Session
import re

def parse_ticket_text(text):
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    result = {}
    # Folio
    for line in lines:
        if 'FOLIO:' in line:
            result['folio'] = line.split(':',1)[1].strip()
            break
    # Monto total
    for line in lines:
        total_match = re.match(r'TOTAL: \$(\d+\.\d{2})', line)
        if total_match:
            result['total'] = float(total_match.group(1))
            break
    return result


def create_ticket(customer_code: str, folio: str, total: float, db: Session):
    print(f"Creating ticket for customer_code: {customer_code}, folio: {folio}, total: {total}")
    user = db.query(User).filter(User.customer_code == customer_code).first()
    if not user:
        raise ValueError("User not registered.")
    ticket = Ticket(customer_code=customer_code, folio=folio, total=total)
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket


def delete_ticket(customer_code: str , folio: str, db: Session):
    ticket = db.query(Ticket).filter(Ticket.customer_code == customer_code, Ticket.folio == folio).first()
    if not ticket:
        raise ValueError("Ticket not found.")
    db.delete(ticket)
    db.commit()
    return True

def get_all_tickets(db: Session):
    try:
        tickets = db.query(Ticket).all()
        return tickets
    except Exception as e:
        raise ValueError(f"Database error: {str(e)}")
    

def get_ticket(customer_code: str, folio: str,db: Session):
    try:
        ticket = db.query(Ticket).filter(Ticket.customer_code == customer_code, Ticket.folio == folio).first()
        if not ticket:
            raise ValueError("Ticket not found.")
        return ticket
    except Exception as e:
        raise ValueError(f"Database error: {str(e)}")