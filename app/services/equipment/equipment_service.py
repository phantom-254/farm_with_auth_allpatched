from sqlalchemy.orm import Session
from typing import List, Optional

from app.schemas.equipment.equipment_schema import EquipmentCreate, EquipmentUpdate
from app.models.equipment.equipment_model import Equipment
from app.repositories.equipment.equipment_repo import (
    create_equipment, get_equipment_by_id, get_all_equipment,
    update_equipment, delete_equipment
)

def create_equipment_service(equipment: EquipmentCreate, db: Session) -> Equipment:
    return create_equipment(equipment, db)

def get_equipment_by_id_service(equipment_id: str, db: Session) -> Optional[Equipment]:
    return get_equipment_by_id(equipment_id, db)

def get_all_equipment_service(db: Session) -> List[Equipment]:
    return get_all_equipment(db)

def update_equipment_service(equipment_id: str, data: EquipmentUpdate, db: Session) -> Optional[Equipment]:
    return update_equipment(equipment_id, data, db)

def delete_equipment_service(equipment_id: str, db: Session) -> bool:
    return delete_equipment(equipment_id, db)
