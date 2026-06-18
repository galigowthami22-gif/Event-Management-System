from sqlalchemy.orm import Session
from models.user_model import User
from utils.security import hash_password, verify_password, create_access_token, create_refresh_token, verify_token

def register_user(data, db: Session):
    existing_user = db.query(User).filter(User.email == data.email).first()

    if existing_user:
        raise Exception("Email already exists")

    user = User(username=data.username, email=data.email, password=hash_password(data.password), role=data.role)

    db.add(user)
    db.commit()
    db.refresh(user)

    return user

def login_user(db: Session, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()

    if not user:
        raise Exception("Invalid credentials")

    if not verify_password(password, user.password):
        raise Exception("Invalid credentials")

    access_token = create_access_token({"sub": str(user.id)})
    refresh_token = create_refresh_token({"sub": str(user.id)})

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"}

def refresh_access_token(refresh_token):
    user_id = verify_token(refresh_token)
    if not user_id:
        raise Exception("Invalid Refresh Token")

    access_token = create_access_token({"sub": str(user_id)})
    return {"access_token": access_token}

def forgot_password(email, db: Session):
    user = db.query(User).filter(User.email == email).first()

    if not user:
        raise Exception("User not found")

    token = create_access_token({"sub": str(user.id)})

    return {"reset_token": token}

def reset_password(token, new_password, db: Session):
    user_id = verify_token(token)

    if not user_id:
        raise Exception("Invalid Token")

    user = db.query(User).filter(User.id == int(user_id)).first()
    user.password = hash_password(new_password)
    db.commit()

    return {"Info": "Password updated"}