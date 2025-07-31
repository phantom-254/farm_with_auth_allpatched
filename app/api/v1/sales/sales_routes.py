from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.services.sales.sales_service import (
    create_sale, get_all_sales, get_sale_by_id,
    update_sale, delete_sale
)
from app.schemas.sales.sales_schema import (
    SaleCreate, SaleUpdate, SaleResponse
)
from app.db.session import get_db

router = APIRouter(prefix="/sales")

# Create sale
@router.post("/sales", response_model=SaleResponse)
def create_sale_route(sale: SaleCreate, db: Session = Depends(get_db)):
    return create_sale(sale, db)

# Get all sales
@router.get("/sales", response_model=List[SaleResponse])
def get_all_sales_route(db: Session = Depends(get_db)):
    return get_all_sales(db)

# Get sale by ID
@router.get("/sales/{sale_id}", response_model=SaleResponse)
def get_sale_by_id_route(sale_id: str, db: Session = Depends(get_db)):
    sale = get_sale_by_id(sale_id, db)
    if not sale:
        raise HTTPException(status_code=404, detail="Sale not found")
    return sale

# Update sale
@router.put("/sales/{sale_id}", response_model=SaleResponse)
def update_sale_route(sale_id: str, sale: SaleUpdate, db: Session = Depends(get_db)):
    updated = update_sale(sale_id, sale, db)
    if not updated:
        raise HTTPException(status_code=404, detail="Sale not found")
    return updated

# Delete sale
@router.delete("/sales/{sale_id}")
def delete_sale_route(sale_id: str, db: Session = Depends(get_db)):
    deleted = delete_sale(sale_id, db)
    if not deleted:
        raise HTTPException(status_code=404, detail="Sale not found")
    return {"message": "Sale deleted successfully"}
