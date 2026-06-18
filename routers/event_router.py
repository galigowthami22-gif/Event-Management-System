from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.event_model import Event
from schemas.event_schema import  EventCreate, EventUpdate
from services.event_service import create_event, get_all_events, get_event_by_id, update_event, delete_event
from dependencies.current_user import current_user
from dependencies.rbac import require_role
from fastapi import Query

router = APIRouter(prefix="/events", tags=["Events"])

@router.post("/")
def create_new_event(payload: EventCreate, db: Session = Depends(get_db), current_user=Depends(require_role(["Admin", "Organizer"]))):
    return create_event(db, payload, current_user.id)

@router.get("/")
def list_events(db: Session = Depends(get_db)):
    return get_all_events(db)

@router.get("/{event_id}")
def get_event(event_id: int, db: Session = Depends(get_db)):
    event = get_event_by_id(db, event_id)

    if not event:
        raise HTTPException(404, "Event not found")
    return event

@router.put("/{event_id}")
def edit_event(event_id: int, payload: EventUpdate, db: Session = Depends(get_db), current_user=Depends(require_role(["Admin", "Organizer"]))):
    event = get_event_by_id(db, event_id)

    if not event:
        raise HTTPException(404, "Event not found")
    return update_event(db, event, payload)

@router.delete("/{event_id}")
def remove_event(event_id: int, db: Session = Depends(get_db), current_user=Depends(require_role(["Admin"]))):
    event = get_event_by_id(db, event_id)

    if not event:
        raise HTTPException(404, "Event not found")

    delete_event(db, event)
    return {"Info":"Event deleted"}

@router.get("/search/")
def search_events(keyword: str, db: Session = Depends(get_db)):
    return db.query(Event).filter(Event.name.ilike(f"%{keyword}%")).all()

@router.get("/category/{category_id}")
def filter_category(category_id: int, db: Session = Depends(get_db)):
    return db.query(Event).filter(Event.category_id == category_id).all()

@router.get("/paginated/")
def paginated_events(page: int = 1, limit: int = 10, db: Session = Depends(get_db)):
    skip = (page - 1) * limit
    return db.query(Event).offset(skip).limit(limit).all()

@router.get("/sorted/")
def sorted_events(db: Session = Depends(get_db)):
    return db.query(Event).order_by(Event.start_date.desc()).all()