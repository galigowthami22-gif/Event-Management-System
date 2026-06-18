from sqlalchemy import Column, Integer, String
from database import Base

class RefreshToken(Base):

    __tablename__ = "refresh_tokens"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    token = Column(String(500), unique=True)