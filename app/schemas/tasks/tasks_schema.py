from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TaskBase(BaseModel):
    assigned: str
    status: str

class TaskCreate(TaskBase):
    activity_id: int

class TaskUpdate(BaseModel):
    assigned: Optional[str]
    status: Optional[str]

class TaskResponse(TaskBase):
    task_id: int
    activity_id: int
    is_deleted: bool
    deleted_at: Optional[datetime]

    class Config:
        from_attributes = True
