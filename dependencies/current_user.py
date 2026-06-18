from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from dependencies.dependency import oauth2_scheme
from utils.security import verify_token
from models.user_model import User

def current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    
    user_id = verify_token(token)
    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid Token")

    user = db.query(User).filter(User.id == int(user_id)).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user