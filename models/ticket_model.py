from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base

class Ticket(Base):

    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    ticket_number = Column(String(100), unique=True)
    registration_id = Column(Integer, ForeignKey("registrations.id"))
    status = Column(String(50), default="Active")