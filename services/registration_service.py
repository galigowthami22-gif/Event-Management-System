from fastapi import HTTPException
from sqlalchemy.orm import Session
from models.registration_model import Registration
from models.event_model import Event

def register_for_event(db: Session, user_id: int, event_id: int):
    
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    existing_registration = db.query(Registration).filter(Registration.user_id == user_id, Registration.event_id == event_id).first()
    if existing_registration:
        raise HTTPException(status_code=400, detail="Already registered")

    total_registered = db.query(Registration).filter(Registration.event_id == event_id, Registration.status == "Registered").count()
    if total_registered >= event.capacity:
        raise HTTPException(status_code=400, detail="Event is full")

    registration = Registration(user_id=user_id, event_id=event_id)

    db.add(registration)
    db.commit()
    db.refresh(registration)

    return registration

def cancel_registration(db: Session, registration):
    registration.status = "Cancelled"

    db.commit()
    db.refresh(registration)
    return registration