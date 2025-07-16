from sqlalchemy.orm import Session
from typing import List, Optional

from app.schemas.sales.sales_schema import SaleCreate, SaleUpdate
from app.models.sales.sales_model import Sale
from app.repositories.sales.sales_repo import (
    create_sale, get_sale_by_id, get_all_sales,
    update_sale, delete_sale
)

def create_sale_service(sale: SaleCreate, db: Session) -> Sale:
    return create_sale(sale, db)

def get_sale_by_id_service(sale_id: str, db: Session) -> Optional[Sale]:
    return get_sale_by_id(sale_id, db)

def get_all_sales_service(db: Session) -> List[Sale]:
    return get_all_sales(db)

def update_sale_service(sale_id: str, data: SaleUpdate, db: Session) -> Optional[Sale]:
    return update_sale(sale_id, data, db)

def delete_sale_service(sale_id: str, db: Session) -> bool:
    return delete_sale(sale_id, db)
