from pydantic import BaseModel

class TicketCreate(BaseModel):

    registration_id: int