from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models.event_model import Event
from models.registration_model import Registration
from models.attendance_model import Attendance

router = APIRouter(prefix="/reports", tags=["Reports"])

@router.get("/events")
def event_report(db: Session = Depends(get_db)):
    return db.query(Event).all()

@router.get("/registrations")
def registration_report(db: Session = Depends(get_db)):
    return db.query(Registration).all()

@router.get("/attendance")
def attendance_report(db: Session = Depends(get_db)):
    return db.query(Attendance).all()