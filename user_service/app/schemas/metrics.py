from pydantic import BaseModel
from typing import List, Dict

class UserCluster(BaseModel):
    user_id: str
    cluster: int

class MetricsPayload(BaseModel):
    users: List[UserCluster]
    cluster_t30_means: Dict[int, float]
    number_of_coupons: int
    expiration_days: int
    percentage_off: float
    incentive_percentage: float
