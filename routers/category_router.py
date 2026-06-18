from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models.category_model import Category
from schemas.category_schema import CategoryCreate, CategoryUpdate
from dependencies.rbac import require_role

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.post("/")
def create_category(payload: CategoryCreate, db: Session = Depends(get_db), current_user=Depends(require_role(["Admin"]))):
    category = Category(**payload.dict())

    db.add(category)
    db.commit()
    db.refresh(category)
    return category


@router.get("/")
def get_categories(db: Session = Depends(get_db)):
    return db.query(Category).all()

@router.put("/{category_id}")
def update_category(category_id: int,payload: CategoryUpdate, db: Session = Depends(get_db), current_user=Depends(require_role(["Admin"]))):
    category = db.query(Category).filter(Category.id == category_id).first()

    for key, value in payload.dict(exclude_unset=True).items():
        setattr(category, key, value)
    db.commit()
    return category

@router.delete("/{category_id}")
def delete_category(category_id: int, db: Session = Depends(get_db), current_user=Depends(require_role(["Admin"]))):
    category = db.query(Category).filter(Category.id == category_id).first()

    db.delete(category)
    db.commit()
    return {"Info":"Category deleted"}