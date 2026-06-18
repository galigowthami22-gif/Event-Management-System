from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas.role_schema import RoleCreate, RoleUpdate
from models.role_model import Role
from services.role_service import create_role, get_all_roles, get_role, delete_role
from dependencies.rbac import require_role

router = APIRouter(prefix="/roles", tags=["Roles"])

@router.post("/")
def add_role(payload: RoleCreate, db: Session = Depends(get_db), current_user=Depends(require_role(["Admin"]))):
    return create_role(db, payload)

@router.get("/")
def list_roles(db: Session = Depends(get_db)):
    return get_all_roles(db)


@router.get("/{role_id}")
def get_single_role(role_id: int, db: Session = Depends(get_db)):
    role = get_role(db, role_id)

    if not role:
        raise HTTPException(status_code=404, detail="Role not found")
    return role

@router.put("/{role_id}")
def update_role(role_id: int, payload: RoleUpdate, db: Session = Depends(get_db), current_user=Depends(require_role(["Admin"]))):
    role = get_role(db, role_id)

    if not role:
        raise HTTPException(status_code=404, detail="Role not found")

    for key, value in payload.dict(exclude_unset=True).items():
        setattr(role, key, value)
    db.commit()
    db.refresh(role)
    return role

@router.delete("/{role_id}")
def remove_role(role_id: int, db: Session = Depends(get_db), current_user=Depends(require_role(["Admin"]))):
    role = get_role(db, role_id)

    if not role:
        raise HTTPException(status_code=404, detail="Role not found")
    delete_role(db, role)
    return {"Info": "Role deleted"}