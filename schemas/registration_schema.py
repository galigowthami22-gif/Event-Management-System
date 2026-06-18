from pydantic import BaseModel

class RegistrationCreate(BaseModel):

    event_id: int

class RegistrationResponse(BaseModel):

    id: int
    user_id: int
    event_id: int
    status: str

    class Config:
        from_attributes = True