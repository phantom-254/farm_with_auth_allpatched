from pydantic import BaseModel
from typing import Optional,Literal
from datetime import date, datetime

class AnimalBase(BaseModel):
    name: Optional[str]
    species: str
    breed: str
    birth_date: date
    health_status: str =Literal("Healthy","Sick","On Medication") 
    status: Optional[str] = "Active"
    notes: Optional[str]

class AnimalCreate(AnimalBase):
    project_id: int

class AnimalUpdate(BaseModel):
    name: Optional[str]
    species: Optional[str]
    breed: Optional[str]
    birth_date: Optional[date]
    health_status: Optional[str]
    status: Optional[str]
    notes: Optional[str]

class AnimalResponse(AnimalBase):
    animal_id: int
    project_id: int
    is_deleted: bool
    deleted_at: Optional[datetime]

    class Config:
        from_attributes = True
