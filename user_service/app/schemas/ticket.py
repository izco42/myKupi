from pydantic import BaseModel
from typing import Optional


class TicketResponse(BaseModel):
    id : Optional[int] = None
    folio: str
    total: float
    customer_code: str


class TicketManualRequest(BaseModel):
    customer_code: str
    folio: str
    total: float


class Ticket(BaseModel):
    customer_code: str
    folio: str
    