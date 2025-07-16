from sqlalchemy.orm import Session
from datetime import datetime
from app.models.sales.sales_model import Sale
from app.schemas.sales.sales_schema import SaleCreate, SaleUpdate  # assuming you have these

# Create
def create_sale(sale: SaleCreate, db: Session):
    db_sale = Sale(
        sale_id=sale.sale_id,
        product_name=sale.product_name,
        quantity=sale.quantity,
        price=sale.price,
        total=sale.quantity * sale.price,
        buyer=sale.buyer,
        date=sale.date or datetime.utcnow()
    )
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    return db_sale

# Get all active sales
def get_all_sales(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Sale).filter(Sale.is_deleted == False).offset(skip).limit(limit).all()

# Get sale by ID
def get_sale_by_id(sale_id: int, db: Session):
    return db.query(Sale).filter(Sale.sale_id == sale_id, Sale.is_deleted == False).first()

# Update
def update_sale(sale_id: int, update_data: dict, db: Session):
    sale = db.query(Sale).filter(Sale.sale_id == sale_id, Sale.is_deleted == False).first()
    if not sale:
        return None
    for key, value in update_data.items():
        if hasattr(sale, key):
            setattr(sale, key, value)

    # Recalculate total if quantity or price changed
    if 'quantity' in update_data or 'price' in update_data:
        sale.total = sale.quantity * sale.price

    db.commit()
    db.refresh(sale)
    return sale

# Soft delete
def delete_sale(sale_id: int, db: Session):
    sale = db.query(Sale).filter(Sale.sale_id == sale_id, Sale.is_deleted == False).first()
    if not sale:
        return None
    sale.is_deleted = True
    sale.deleted_at = datetime.utcnow()
    db.commit()
    db.refresh(sale)
    return sale

# Filter by product name or buyer 
def filter_sales(db: Session, product_name: str = None, buyer: str = None):
    query = db.query(Sale).filter(Sale.is_deleted == False)
    if product_name:
        query = query.filter(Sale.product_name.ilike(f"%{product_name}%"))
    if buyer:
        query = query.filter(Sale.buyer.ilike(f"%{buyer}%"))
    return query.all()
