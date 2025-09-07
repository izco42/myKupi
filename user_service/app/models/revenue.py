from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from core.db import Base

class RevenueMetric(Base):
    __tablename__ = "revenue_metrics"

    id = Column(Integer, primary_key=True, index=True)
    customer_code = Column(String(5), ForeignKey("users.customer_code"), nullable=False)

    cluster = Column(Integer, nullable=False)
    ticket_base_promedio = Column(Float, nullable=False)
    gasto_real = Column(Float, nullable=False)
    diferencia = Column(Float, nullable=False)
    fN = Column(Integer, nullable=False)

    periodo_inicio = Column(DateTime, nullable=False)
    periodo_fin = Column(DateTime, nullable=False)

    created_at = Column(DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
