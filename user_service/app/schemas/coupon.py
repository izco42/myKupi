from pydantic import BaseModel, Field
from typing import Optional

class CouponRedemptionPayload(BaseModel):
    code: str = Field(..., example="09e87f")
    phone: str = Field(..., example="3325368596")