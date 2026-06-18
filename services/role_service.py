from sqlalchemy.orm import Session
from models.role_model import Role

def create_role(db: Session, payload):
    role = Role(name=payload.name, description=payload.description)
    db.add(role)
    db.commit()
    db.refresh(role)
    return role

def get_all_roles(db: Session):
    return db.query(Role).all()

def get_role(db: Session, role_id: int):
    return db.query(Role).filter(Role.id == role_id).first()

def delete_role(db: Session, role):
    db.delete(role)
    db.commit()