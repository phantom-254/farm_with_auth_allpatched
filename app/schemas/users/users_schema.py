# User Schemas Validation
import datetime
from pydantic import BaseModel

class UserBase(BaseModel):
    username: str
    email: str
    password: str
    name: str
    role: str

class UserCreate(UserBase):
    pass

class UserResponse(UserBase):
    id: int
    email: str
    name: str
    role: str
    is_active: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime

    class Config:
        from_attributes = True