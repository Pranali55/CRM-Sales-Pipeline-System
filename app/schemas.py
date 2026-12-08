from datetime import date, datetime
from pydantic import BaseModel, EmailStr, ConfigDict, Field
from app.models import LeadStatus

class RegisterIn(BaseModel):
    full_name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

class LoginIn(BaseModel):
    email: EmailStr
    password: str

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"

class LeadIn(BaseModel):
    company: str = Field(min_length=1, max_length=160)
    contact_name: str = Field(min_length=1, max_length=120)
    email: EmailStr
    phone: str | None = None
    source: str = "Website"
    status: LeadStatus = LeadStatus.new
    deal_value: float = Field(default=0, ge=0)
    expected_close_date: date | None = None
    notes: str | None = None

class LeadUpdate(BaseModel):
    company: str | None = None
    contact_name: str | None = None
    email: EmailStr | None = None
    phone: str | None = None
    source: str | None = None
    status: LeadStatus | None = None
    deal_value: float | None = Field(default=None, ge=0)
    expected_close_date: date | None = None
    notes: str | None = None

class LeadOut(LeadIn):
    id: int
    owner_id: int
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)

class ActivityIn(BaseModel):
    activity_type: str = Field(min_length=2, max_length=40)
    description: str = Field(min_length=2)
    follow_up_date: date | None = None

class ActivityOut(ActivityIn):
    id: int
    lead_id: int
    user_id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
