import uuid
from fastapi import HTTPException
from sqlalchemy.orm import Session
from models.ticket_model import Ticket
from models.registration_model import Registration

def generate_ticket(db: Session, registration_id: int):
    registration = db.query(Registration).filter(Registration.id == registration_id).first()

    if not registration:
        raise HTTPException(status_code=404, detail="Registration not found")
    existing_ticket = db.query(Ticket).filter(Ticket.registration_id == registration_id).first()

    if existing_ticket:
        return existing_ticket
    ticket = Ticket(registration_id=registration_id, ticket_number="TKT-" + str(uuid.uuid4())[:8].upper())
   
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    
    return ticket

def validate_ticket(db: Session, ticket_number: str):
    ticket = db.query(Ticket).filter(Ticket.ticket_number == ticket_number).first()

    if not ticket:
        raise HTTPException(status_code=404, detail="Invalid Ticket")
    return ticket