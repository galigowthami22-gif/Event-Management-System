from sqlalchemy.orm import Session
from models.event_model import Event

def create_event(db: Session, payload, organizer_id):
    event = Event(name=payload.name, description=payload.description, start_date=payload.start_date, end_date=payload.end_date, venue=payload.venue, capacity=payload.capacity, category_id=payload.category_id, organizer_id=organizer_id)

    db.add(event)
    db.commit()
    db.refresh(event)

    return event

def get_all_events(db: Session):
    return db.query(Event).all()

def get_event_by_id(db: Session, event_id: int):
    return db.query(Event).filter(Event.id == event_id).first()

def update_event(db: Session, event, payload):
    for key, value in payload.dict(exclude_unset=True).items():
        setattr(event, key, value)

    db.commit()
    db.refresh(event)
    return event

def delete_event(db: Session, event):
    db.delete(event)
    db.commit()