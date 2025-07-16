from sqlalchemy.orm import Session
from app.models.equipment.equipment_model import Equipment
from app.schemas.equipment.equipment_schema import EquipmentCreate, EquipmentUpdate
from datetime import datetime

# Create
def create_equipment(equipment: EquipmentCreate, db: Session):
    db_equipment = Equipment(
        equipment_id=equipment.equipment_id,
        name=equipment.name,
        purchase_date=equipment.purchase_date,
        status=equipment.status
    )
    db.add(db_equipment)
    db.commit()
    db.refresh(db_equipment)
    return db_equipment

# Get all
def get_all_equipment(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Equipment).filter(Equipment.is_deleted == False).offset(skip).limit(limit).all()

# Get by ID
def get_equipment_by_id(equipment_id: str, db: Session):
    return db.query(Equipment).filter(Equipment.equipment_id == equipment_id, Equipment.is_deleted == False).first()

# Update
def update_equipment(equipment_id: str, update_data: dict, db: Session):
    equipment = db.query(Equipment).filter(Equipment.equipment_id == equipment_id, Equipment.is_deleted == False).first()
    if not equipment:
        return None
    for key, value in update_data.items():
        setattr(equipment, key, value)
    db.commit()
    db.refresh(equipment)
    return equipment



# Soft delete
def delete_equipment(equipment_id: str, db: Session):
    equipment = db.query(Equipment).filter(Equipment.equipment_id == equipment_id, Equipment.is_deleted == False).first()
    if not equipment:
        return None
    equipment.is_deleted = True
    equipment.deleted_at = datetime.utcnow()
    db.commit()
    db.refresh(equipment)
    return equipment

# Mark as sold
def mark_equipment_as_sold(equipment_id: str, db: Session):
    equipment = db.query(Equipment).filter(Equipment.equipment_id == equipment_id, Equipment.is_deleted == False).first()
    if not equipment:
        return None
    equipment.status = "Sold"
    db.commit()
    db.refresh(equipment)
    return equipment

