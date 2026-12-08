from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies import get_current_user
from app.models import Lead, Activity, User
from app.schemas import ActivityIn, ActivityOut

router = APIRouter(prefix="/api/leads/{lead_id}/activities", tags=["Lead activities"])

def owned_lead(lead_id, db, user):
    lead = db.query(Lead).filter(Lead.id == lead_id, Lead.owner_id == user.id).first()
    if not lead: raise HTTPException(status_code=404, detail="Lead not found")
    return lead

@router.post("", response_model=ActivityOut, status_code=201)
def add_activity(lead_id: int, payload: ActivityIn, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    owned_lead(lead_id, db, user)
    activity = Activity(**payload.model_dump(), lead_id=lead_id, user_id=user.id)
    db.add(activity); db.commit(); db.refresh(activity)
    return activity

@router.get("", response_model=list[ActivityOut])
def list_activities(lead_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    owned_lead(lead_id, db, user)
    return db.query(Activity).filter(Activity.lead_id == lead_id).order_by(Activity.created_at.desc()).all()
