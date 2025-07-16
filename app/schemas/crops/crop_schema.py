from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime

class CropBase(BaseModel):
    name: str
    variety: str
    planting_date: date
    expected_harvest_date: Optional[date]
    status: str 
    notes: Optional[str]

class CropCreate(CropBase):
    project_id: int

class CropUpdate(BaseModel):
    name: Optional[str]
    variety: Optional[str]
    planting_date: Optional[date]
    expected_harvest_date: Optional[date]
    status: Optional[str]
    notes: Optional[str]

class CropResponse(CropBase):
    crop_id: int
    project_id: int
    is_deleted: bool
    deleted_at: Optional[datetime]

    class Config:
        from_attributes = True
