from pydantic import BaseModel
from typing import Optional,Literal
from datetime import date, datetime

class EquipmentBase(BaseModel):
    name: str
    purchase_date: date
    status: str = Literal ["Damaged,Slightly Damaged,Good Condition"]


class EquipmentCreate(EquipmentBase):
    equipment_id: str 


class EquipmentUpdate(BaseModel):
    name: Optional[str] = None
    purchase_date: Optional[date] = None
    status: Optional[str] = None

class EquipmentResponse(EquipmentBase):
    equipment_id: str
    is_deleted: bool
    deleted_at: Optional[datetime]

    class Config:
        from_attributes = True

    