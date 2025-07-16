from sqlalchemy.orm import Session
from app.models.yields.yield_model import Yield
from app.schemas.yields.yields_schema import YieldCreate, YieldUpdate
from datetime import datetime

# Create yield
def create_yields(yield_data: YieldCreate, db: Session):
    db_yield = Yield(
        yield_id=yield_data.yield_id,
        project_id=yield_data.project_id,
        date=yield_data.date,
        type=yield_data.type,
        quantity=yield_data.quantity,
        notes=yield_data.notes
    )
    db.add(db_yield)
    db.commit()
    db.refresh(db_yield)
    return db_yield

# Get all yields (excluding soft-deleted)
def get_all_yields(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Yield).filter(Yield.is_deleted == False).offset(skip).limit(limit).all()

# Get yield by ID
def get_yield_by_id(yield_id: int, db: Session):
    return db.query(Yield).filter(Yield.yield_id == yield_id, Yield.is_deleted == False).first()

# Update yield
def update_yield(yield_id: int, update_data: dict, db: Session):
    db_yield = db.query(Yield).filter(Yield.yield_id == yield_id, Yield.is_deleted == False).first()
    if not db_yield:
        return None
    for key, value in update_data.items():
        if hasattr(db_yield, key):
            setattr(db_yield, key, value)
    db.commit()
    db.refresh(db_yield)
    return db_yield

# Soft delete
def delete_yield(yield_id: int, db: Session):
    db_yield = db.query(Yield).filter(Yield.yield_id == yield_id, Yield.is_deleted == False).first()
    if not db_yield:
        return None
    db_yield.is_deleted = True
    db_yield.deleted_at = datetime.utcnow()
    db.commit()
    db.refresh(db_yield)
    return db_yield


