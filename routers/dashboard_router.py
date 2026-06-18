from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime
from database import get_db
from models.event_model import Event
from models.registration_model import Registration
from sqlalchemy import func

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/total-events")
def total_events(db: Session = Depends(get_db)):
    return {"total_events":db.query(Event).count()}

@router.get("/total-participants")
def total_participants(db: Session = Depends(get_db)):
    return {"participants":db.query(Registration.user_id).distinct().count()}

@router.get("/upcoming-events")
def upcoming_events(db: Session = Depends(get_db)):
    return db.query(Event).filter(Event.start_date > datetime.utcnow()).all()

@router.get("/completed-events")
def completed_events(db: Session = Depends(get_db)):
    return db.query(Event).filter(Event.end_date < datetime.utcnow()).all()

@router.get("/registration-count")
def registration_count(db: Session = Depends(get_db)):
    result = (db.query(Registration.event_id, func.count(Registration.id).label("count")).group_by(Registration.event_id).all())

    return [{
            "event_id": row.event_id,
            "registration_count": row.count}
        for row in result]