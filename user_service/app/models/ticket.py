from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy import DateTime
from datetime import datetime, timezone
from core.db import Base

class Ticket(Base):
    __tablename__ = "tickets"
    id = Column(Integer, primary_key=True, index=True)
    folio = Column(String, nullable=False, unique=True)
    total = Column(Float, nullable=False)
    phone = Column(String(10), ForeignKey("users.phone"), nullable=False)
    created_at = Column(DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
