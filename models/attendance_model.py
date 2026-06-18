from sqlalchemy import Column, Integer, Boolean, ForeignKey, DateTime
from datetime import datetime
from database import Base

class Attendance(Base):

    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    event_id = Column(Integer, ForeignKey("events.id"))
    attended = Column(Boolean, default=False)
    attendance_time = Column(DateTime, default=datetime.utcnow)