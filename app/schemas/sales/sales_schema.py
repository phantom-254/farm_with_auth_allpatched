from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class SaleBase(BaseModel):
    product: str
    quantity: float
    amount: float
    buyer: str
    date: datetime

class SaleCreate(SaleBase):
    project_id: int

class SaleUpdate(BaseModel):
    product: Optional[str]
    quantity: Optional[float]
    amount: Optional[float]
    buyer: Optional[str]
    date: Optional[datetime]

class SaleResponse(SaleBase):
    sale_id: int
    project_id: int
    is_deleted: bool
    deleted_at: Optional[datetime]

    class Config:
        from_attributes = True
