from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime

class YieldBase(BaseModel):
    type: str
    quantity: float
    date: date
    notes: Optional[str] = None

class YieldCreate(YieldBase):
    project_id: int

class YieldUpdate(BaseModel):
    type: Optional[str]
    quantity: Optional[float]
    date: Optional[date]
    notes: Optional[str]

class YieldResponse(YieldBase):
    yield_id: int
    project_id: int
    is_deleted: bool
    deleted_at: Optional[datetime]

    class Config:
        from_attributes = True

