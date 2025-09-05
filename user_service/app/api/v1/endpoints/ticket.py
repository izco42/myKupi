from fastapi import APIRouter, HTTPException, Form, UploadFile, File , Depends
from schemas.ticket import TicketResponse
from services.ticket import parse_ticket_text , create_ticket
from core.db import get_db
from sqlalchemy.orm import Session
from PIL import Image
import pytesseract
import io

router = APIRouter()

@router.post("/ticket", response_model=TicketResponse)
async def ticket(phone: str = Form(...), ticket: UploadFile = File(...), db: Session = Depends(get_db)):
    phone_clean = phone.strip()
    if not phone_clean.isdigit() or len(phone_clean) != 10:
        raise HTTPException(status_code=400, detail="Phone number must be exactly 10 digits, no spaces or other characters.")
    
    try:
        contents = await ticket.read()
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error reading file: {str(e)}")
    try:
        image = Image.open(io.BytesIO(contents))
        extracted_text = pytesseract.image_to_string(image)
    except Exception as e:
        extracted_text = f"Error during image processing: {str(e)}"
    parsed = parse_ticket_text(extracted_text) if extracted_text and not extracted_text.startswith("Error") else None


    folio_invalid = (not parsed or 'folio' not in parsed or not parsed['folio'] or not str(parsed['folio']).strip())
    total_invalid = (not parsed or 'total' not in parsed or parsed['total'] is None or str(parsed['total']).strip() == '')
    if folio_invalid or total_invalid:
        raise HTTPException(status_code=400, detail="It was not possible to read the folio or the total amount. Please resend the ticket.")
    
    try:
        new_ticket = create_ticket(phone_clean, parsed['folio'], parsed['total'], db)
    except Exception as e:
        db.rollback()
        if  "UNIQUE constraint failed: tickets.folio" in str(e) :
            raise HTTPException(status_code=400, detail="ticket already registered.")
        print(f"error {str(e)}")
        raise HTTPException(status_code=400, detail=f"Database error: {str(e)}")
    
    response = TicketResponse(
        id = new_ticket.id,
        folio=new_ticket.folio,
        total=new_ticket.total,
        received_phone=new_ticket.phone
    )

    print(response)

    return response

@router.post("/ticket/manual", response_model=TicketResponse)
async def ticket_manual(phone: str = Form(...), folio: str = Form(...), total: float = Form(...), db: Session = Depends(get_db)):
    phone_clean = phone.strip()
    if not phone_clean.isdigit() or len(phone_clean) != 10:
        raise HTTPException(status_code=400, detail="Phone number must be exactly 10 digits, no spaces or other characters.")
    
    folio_clean = folio.strip()
    if not folio_clean:
        raise HTTPException(status_code=400, detail="Folio cannot be empty.")
    
    if total is None or total <= 0:
        raise HTTPException(status_code=400, detail="Total amount must be a positive number.")
    
    try:
        new_ticket = create_ticket(phone_clean, folio_clean, total, db)
    except Exception as e:
        db.rollback()
        if  "UNIQUE constraint failed: tickets.folio" in str(e) :
            raise HTTPException(status_code=400, detail="ticket already registered.")
        print(f"error {str(e)}")
        raise HTTPException(status_code=400, detail=f"Database error: {str(e)}")
    
    response = TicketResponse(
        id = new_ticket.id,
        folio=new_ticket.folio,
        total=new_ticket.total,
        received_phone=new_ticket.phone
    )

    print(response)

    return response

