from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.attendance_schema import AttendanceCreate
from services.attendance_service import mark_attendance
from models.attendance_model import Attendance
from dependencies.rbac import require_role

router = APIRouter(prefix="/attendance", tags=["Attendance"])

@router.post("/")
def create_attendance(payload: AttendanceCreate, db: Session = Depends(get_db), current_user=Depends(require_role(["Admin", "Organizer"]))):
    return mark_attendance(db, payload.user_id, payload.event_id)

@router.get("/")
def all_attendance(db: Session = Depends(get_db)):
    return db.query(Attendance).all()


@router.get("/event/{event_id}")
def event_attendance(event_id: int, db: Session = Depends(get_db)):
    return db.query(Attendance).filter(Attendance.event_id == event_id).all()

@router.get("/summary/{event_id}")
def attendance_summary(event_id: int, db: Session = Depends(get_db)):
    total = db.query(Attendance).filter(Attendance.event_id == event_id).count()
    present = db.query(Attendance).filter(Attendance.event_id == event_id, Attendance.attended == True).count()
    absent = total - present

    return {"event_id": event_id, "total_records": total, "present": present, "absent": absent}