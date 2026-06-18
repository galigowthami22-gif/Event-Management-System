from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.ticket_schema import TicketCreate
from services.ticket_service import generate_ticket, validate_ticket
from models.ticket_model import Ticket

router = APIRouter(prefix="/tickets", tags=["Tickets"])

@router.post("/generate")
def create_ticket(payload: TicketCreate, db: Session = Depends(get_db)):
    return generate_ticket(db, payload.registration_id)

@router.get("/{ticket_number}")
def get_ticket(ticket_number: str, db: Session = Depends(get_db)):
    return validate_ticket(db, ticket_number)

@router.put("/cancel/{ticket_id}")
def cancel_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    ticket.status = "Cancelled"

    db.commit()
    return {"Info":"Ticket Cancelled"}