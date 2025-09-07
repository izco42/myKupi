from core.db import Base
from sqlalchemy import Column, String, ForeignKey, Integer, Float

class ClusterMetrics(Base):
    __tablename__ = "cluster_metrics"
    id = Column(Integer, primary_key=True, index=True)
    customer_code = Column(String(5), ForeignKey("users.customer_code"), nullable=False)
    cluster = Column(Integer, nullable=False)
    cluster_t30_mean = Column(Float, nullable=False)
    number_of_coupons = Column(Integer, nullable=False)
    expiration_days = Column(Integer, nullable=False)
    percentage_off = Column(Float, nullable=False)
    incentive_percentage = Column(Float, nullable=False)