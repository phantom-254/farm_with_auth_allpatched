from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.services.yields.yield_service import (
    create_yields, get_all_yields, get_yield_by_id,
    update_yield, delete_yield
)
from app.schemas.yields.yields_schema import (
    YieldCreate, YieldUpdate, YieldResponse
)
from app.db.session import get_db

router = APIRouter(prefix="/yields")

@router.post("/yields", response_model=YieldResponse)
def create_yield_route(yield_data: YieldCreate, db: Session = Depends(get_db)):
    return create_yield(yield_data, db)

@router.get("/yields", response_model=List[YieldResponse])
def get_all_yields_route(db: Session = Depends(get_db)):
    return get_all_yields(db)

@router.get("/yields/{yield_id}", response_model=YieldResponse)
def get_yield_by_id_route(yield_id: str, db: Session = Depends(get_db)):
    y = get_yield_by_id(yield_id, db)
    if not y:
        raise HTTPException(status_code=404, detail="Yield not found")
    return y

@router.put("/yields/{yield_id}", response_model=YieldResponse)
def update_yield_route(yield_id: str, y: YieldUpdate, db: Session = Depends(get_db)):
    updated = update_yield(yield_id, y, db)
    if not updated:
        raise HTTPException(status_code=404, detail="Yield not found")
    return updated

@router.delete("/yields/{yield_id}")
def delete_yield_route(yield_id: str, db: Session = Depends(get_db)):
    deleted = delete_yield(yield_id, db)
    if not deleted:
        raise HTTPException(status_code=404, detail="Yield not found")
    return {"message": "Yield deleted successfully"}
