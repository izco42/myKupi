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

def create_ticket(phone: str, folio: str, total: float, db: Session):
    print(f"Creating ticket for phone: {phone}, folio: {folio}, total: {total}")
    user = db.query(User).filter(User.phone == phone).first()
    if not user:
        raise ValueError("User not registered.")
    ticket = Ticket(phone=phone, folio=folio, total=total)
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket

