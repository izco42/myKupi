from pydantic import BaseModel
from typing import Optional

class TicketResponse(BaseModel):
    id : Optional[int] = None
    folio: str
    total: float
    received_phone: str 

