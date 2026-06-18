from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey
from database import Base

class Event(Base):

    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text)
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    venue = Column(String(255))
    capacity = Column(Integer)
    organizer_id = Column(Integer, ForeignKey("users.id"))
    category_id = Column(Integer)