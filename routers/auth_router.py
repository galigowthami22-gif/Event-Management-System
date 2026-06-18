from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db
from jose import jwt
from schemas.auth_schema import RegisterSchema, ChangePasswordSchema, ForgotPasswordSchema, ResetPasswordSchema
from models.user_model import User
from services.auth_service import register_user, login_user
from dependencies.current_user import current_user
from utils.security import verify_password, hash_password, create_access_token, SECRET_KEY, ALGORITHM

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register")
def register(payload: RegisterSchema, db: Session = Depends(get_db)):
    return register_user(payload, db)

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    token = login_user(db, form_data.username, form_data.password)

    if not token:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return token

@router.put("/change-password")
def change_password(payload: ChangePasswordSchema, db: Session = Depends(get_db), current_user=Depends(current_user)):
    user = db.query(User).filter(User.id == current_user.id).first()

    if not verify_password(payload.old_password, user.password):
        raise HTTPException(status_code=400, detail="Wrong password")

    user.password = hash_password(payload.new_password)
    db.commit()
    return {"Info":"Password changed successfully"}

@router.post("/forgot-password")
def forgot_password(payload: ForgotPasswordSchema, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()

    if not user:
        raise HTTPException(404, "User not found")
    return {"Info":"User verified"}

@router.put("/reset-password")
def reset_password(payload: ResetPasswordSchema, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()

    if not user:
        raise HTTPException(404, "User not found")
    user.password = hash_password(payload.new_password)
    db.commit()
    return {"Info":"Password reset successful"}

@router.post("/refresh")
def refresh_token(refresh_token: str):
    payload = jwt.decode(refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
    access_token = create_access_token({"sub": payload["sub"]})
    return {"access_token":access_token}