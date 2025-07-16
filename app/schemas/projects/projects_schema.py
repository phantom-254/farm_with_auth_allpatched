from pydantic import BaseModel
from typing import Optional,Literal
from datetime import date, datetime

class ProjectBase(BaseModel):
    name: str
    type: str 
    status:str =Literal ("planned","completed","in progress,paused")
    start_date: date = None
    budget:float = 0.0

class ProjectCreate(ProjectBase):
    pass 

class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    status: Optional[str] = None
    start_date: Optional[date] = None
    budget: Optional[float] = None

class ProjectResponse(ProjectBase):
    project_id: int
    is_deleted: bool
    deleted_at: Optional[datetime] = None

    class Config:
        from_attributes = True
