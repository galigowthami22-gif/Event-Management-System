from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models.audit_log_model import AuditLog
from dependencies.rbac import require_role

router = APIRouter(prefix="/audit-logs", tags=["Audit Logs"])

@router.get("/")
def get_logs(db: Session = Depends(get_db), current_user=Depends(require_role(["Admin"]))):
    return db.query(AuditLog).order_by(AuditLog.timestamp.desc()).all()