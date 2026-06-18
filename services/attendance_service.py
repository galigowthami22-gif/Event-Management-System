from fastapi import HTTPException
from sqlalchemy.orm import Session
from models.attendance_model import Attendance
from models.registration_model import Registration

def mark_attendance(db: Session, user_id: int, event_id: int):
    registration = db.query(Registration).filter(Registration.user_id == user_id, Registration.event_id == event_id, Registration.status == "Registered").first()

    if not registration:
        raise HTTPException(status_code=400, detail="User not registered")
    existing = db.query(Attendance).filter(Attendance.user_id == user_id, Attendance.event_id == event_id).first()

    if existing:
        raise HTTPException(status_code=400, detail="Attendance already marked")
    attendance = Attendance(user_id=user_id, event_id=event_id, attended=True)
    db.add(attendance)
    db.commit()
    db.refresh(attendance)

    return attendance