from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from dependencies.current_user import current_user
from models.registration_model import Registration
from schemas.registration_schema import RegistrationCreate
from services.registration_service import register_for_event, cancel_registration

router = APIRouter(prefix="/registrations", tags=["Registrations"])

@router.post("/")
def register_event(payload: RegistrationCreate, db: Session = Depends(get_db), current_user=Depends(current_user)):
    return register_for_event(db, current_user.id, payload.event_id)

@router.put("/cancel/{registration_id}")
def cancel_event_registration(registration_id: int, db: Session = Depends(get_db), current_user=Depends(current_user)):
    registration = db.query(Registration).filter(Registration.id == registration_id, Registration.user_id == current_user.id).first()

    if not registration:
        raise HTTPException(status_code=404, detail="Registration not found")
    return cancel_registration(db, registration)

@router.get("/my-registrations")
def my_registrations(db: Session = Depends(get_db), current_user=Depends(current_user)):
    return db.query(Registration).filter(Registration.user_id == current_user.id).all()

@router.get("/")
def all_registrations(db: Session = Depends(get_db)):
    return db.query(Registration).all()