from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies import get_current_user
from app.models import Lead, User, LeadStatus
from app.schemas import LeadIn, LeadUpdate, LeadOut

router = APIRouter(prefix="/api/leads", tags=["Leads"])

@router.post("", response_model=LeadOut, status_code=201)
def create_lead(payload: LeadIn, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    lead = Lead(**payload.model_dump(), owner_id=user.id)
    db.add(lead); db.commit(); db.refresh(lead)
    return lead

@router.get("", response_model=list[LeadOut])
def list_leads(status: LeadStatus | None = None, search: str | None = Query(default=None, max_length=120),
               db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    query = db.query(Lead).filter(Lead.owner_id == user.id)
    if status:
        query = query.filter(Lead.status == status)
    if search:
        term = f"%{search}%"
        query = query.filter((Lead.company.ilike(term)) | (Lead.contact_name.ilike(term)) | (Lead.email.ilike(term)))
    return query.order_by(Lead.created_at.desc()).all()

@router.get("/{lead_id}", response_model=LeadOut)
def get_lead(lead_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    lead = db.query(Lead).filter(Lead.id == lead_id, Lead.owner_id == user.id).first()
    if not lead: raise HTTPException(status_code=404, detail="Lead not found")
    return lead

@router.patch("/{lead_id}", response_model=LeadOut)
def update_lead(lead_id: int, payload: LeadUpdate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    lead = db.query(Lead).filter(Lead.id == lead_id, Lead.owner_id == user.id).first()
    if not lead: raise HTTPException(status_code=404, detail="Lead not found")
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(lead, key, value)
    db.commit(); db.refresh(lead)
    return lead

@router.delete("/{lead_id}", status_code=204)
def delete_lead(lead_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    lead = db.query(Lead).filter(Lead.id == lead_id, Lead.owner_id == user.id).first()
    if not lead: raise HTTPException(status_code=404, detail="Lead not found")
    db.delete(lead); db.commit()
