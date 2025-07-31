from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime

class ActivityBase(BaseModel):
    title: str
    date: date
    notes: str
    cost: Optional[float] = 0.0


class ActivityCreate(ActivityBase):
    project_id: int  # Required to associate with a project


class ActivityUpdate(BaseModel):
    title: Optional[str] = None
    date: datetime = None
    notes: Optional[str] = None
    cost: Optional[float] = None

class ActivityResponse(ActivityBase):
    activity_id: str
    project_id: int
    is_deleted: bool
    deleted_at: Optional[datetime]

    class Config:
        from_attributes = True
