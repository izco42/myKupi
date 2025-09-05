from fastapi import APIRouter, HTTPException, Form, UploadFile, File , Depends , Query
from schemas.ticket import TicketResponse , TicketManualRequest , Ticket
from services.ticket import parse_ticket_text , create_ticket , delete_ticket , get_all_tickets , get_ticket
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
async def ticket_manual(data: TicketManualRequest, db: Session = Depends(get_db)):
    phone_clean = data.phone.strip()
    if not phone_clean.isdigit() or len(phone_clean) != 10:
        raise HTTPException(status_code=400, detail="Phone number must be exactly 10 digits, no spaces or other characters.")
    
    folio_clean = data.folio.strip()
    if not folio_clean:
        raise HTTPException(status_code=400, detail="Folio cannot be empty.")
    
    if data.total is None or data.total <= 0:
        raise HTTPException(status_code=400, detail="Total amount must be a positive number.")
    
    try:
        new_ticket = create_ticket(phone_clean, folio_clean, data.total, db)
    except Exception as e:
        db.rollback()
        if "UNIQUE constraint failed: tickets.folio" in str(e):
            raise HTTPException(status_code=400, detail="ticket already registered.")
        print(f"error {str(e)}")
        raise HTTPException(status_code=400, detail=f"Database error: {str(e)}")
    
    response = TicketResponse(
        id=new_ticket.id,
        folio=new_ticket.folio,
        total=new_ticket.total,
        received_phone=new_ticket.phone
    )
    print(response)
    return response

@router.delete("/ticket", response_model=dict)
async def ticket_delete(
    phone: str = Query(...),
    folio: str = Query(...),
    db: Session = Depends(get_db)
):
    phone_clean = phone.strip()
    if not phone_clean.isdigit() or len(phone_clean) != 10:
        raise HTTPException(status_code=400, detail="Phone number must be exactly 10 digits, no spaces or other characters.")
    
    folio_clean = folio.strip()
    if not folio_clean:
        raise HTTPException(status_code=400, detail="Folio cannot be empty.")
    
    try:
        delete_ticket(phone_clean, folio_clean, db)
    except Exception as e:
        db.rollback()
        if "Ticket not found." in str(e):
            raise HTTPException(status_code=404, detail="Ticket not found.")
        print(f"error {str(e)}")
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    
    return {"detail": "Ticket deleted successfully."}

@router.get("/tickets")
async def tickets_get(db: Session = Depends(get_db)):
    try:
        tickets = get_all_tickets(db)
        return tickets
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    
@router.post("/ticket-q")
async def ticket_get(data: Ticket, db: Session = Depends(get_db)):
    phone_clean = data.phone.strip()
    if not phone_clean.isdigit() or len(phone_clean) != 10:
        raise HTTPException(status_code=400, detail="Phone number must be exactly 10 digits, no spaces or other characters.")
    
    folio_clean = data.folio.strip()
    if not folio_clean:
        raise HTTPException(status_code=400, detail="Folio cannot be empty.")
    
    try:
        ticket = get_ticket(phone_clean, folio_clean,db)
        return ticket
    except Exception as e:
        if  "Ticket not found." in str(e) :
            raise HTTPException(status_code=404, detail="Ticket not found.")
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
