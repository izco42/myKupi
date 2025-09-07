from sqlalchemy import Column, String , Boolean , DateTime
from datetime import datetime, timezone
from core.db import Base

class User(Base):
    __tablename__ = "users"
    customer_code = Column(String(5), primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
    telegram_id = Column(String, unique=True, nullable=True)
