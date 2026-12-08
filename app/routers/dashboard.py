from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.dependencies import get_current_user
from app.models import Lead, User, LeadStatus

router = APIRouter(prefix="/api/dashboard", tags=["Dashboard"])

@router.get("/summary")
def summary(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    base = db.query(Lead).filter(Lead.owner_id == user.id)
    total = base.count()
    pipeline = db.query(func.coalesce(func.sum(Lead.deal_value), 0)).filter(
        Lead.owner_id == user.id, Lead.status.notin_([LeadStatus.won, LeadStatus.lost])
    ).scalar()
    won = db.query(func.coalesce(func.sum(Lead.deal_value), 0)).filter(
        Lead.owner_id == user.id, Lead.status == LeadStatus.won
    ).scalar()
    stages = db.query(Lead.status, func.count(Lead.id)).filter(Lead.owner_id == user.id).group_by(Lead.status).all()
    return {"total_leads": total, "pipeline_value": float(pipeline or 0), "won_value": float(won or 0),
            "stage_counts": {status.value: count for status, count in stages}}
