from pydantic import BaseModel
from datetime import datetime

class EventCreate(BaseModel):

    name: str
    description: str
    start_date: datetime
    end_date: datetime
    venue: str
    capacity: int
    category_id: int

class EventUpdate(BaseModel):

    name: str | None = None
    description: str | None = None
    start_date: datetime | None = None
    end_date: datetime | None = None
    venue: str | None = None
    capacity: int | None = None
    category_id: int | None = None

class EventResponse(BaseModel):

    id: int
    name: str
    description: str
    venue: str
    capacity: int

    class Config:
        from_attributes = True