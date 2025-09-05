from pydantic import BaseModel
from typing import Optional

class TicketResponse(BaseModel):
    id : Optional[int] = None
    folio: str
    total: float
    received_phone: str 

class TicketManualRequest(BaseModel):
    phone: str
    folio: str
    total: float

class Ticket(BaseModel):
    phone: str
    folio: str
    