from pydantic import BaseModel

class AttendanceCreate(BaseModel):

    user_id: int
    event_id: int

class AttendanceResponse(BaseModel):

    id: int
    user_id: int
    event_id: int
    attended: bool

    class Config:
        from_attributes = True