from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.services.equipment.equipment_service import (
    create_equipment, get_all_equipment, get_equipment_by_id,
    update_equipment, delete_equipment
)
from app.schemas.equipment.equipment_schema import (
    EquipmentCreate, EquipmentUpdate, EquipmentResponse
)
from app.db.session import get_db

router = APIRouter(prefix="/equipment")

@router.post("/equipment", response_model=EquipmentResponse)
def create_equipment_route(equipment: EquipmentCreate, db: Session = Depends(get_db)):
    return create_equipment(equipment, db)

@router.get("/equipment", response_model=List[EquipmentResponse])
def get_all_equipment_route(db: Session = Depends(get_db)):
    return get_all_equipment(db)

@router.get("/equipment/{equipment_id}", response_model=EquipmentResponse)
def get_equipment_by_id_route(equipment_id: str, db: Session = Depends(get_db)):
    equipment = get_equipment_by_id(equipment_id, db)
    if not equipment:
        raise HTTPException(status_code=404, detail="Equipment not found")
    return equipment

@router.put("/equipment/{equipment_id}", response_model=EquipmentResponse)
def update_equipment_route(equipment_id: str, equipment: EquipmentUpdate, db: Session = Depends(get_db)):
    updated = update_equipment(equipment_id, equipment, db)
    if not updated:
        raise HTTPException(status_code=404, detail="Equipment not found")
    return updated

@router.delete("/equipment/{equipment_id}")
def delete_equipment_route(equipment_id: str, db: Session = Depends(get_db)):
    deleted = delete_equipment(equipment_id, db)
    if not deleted:
        raise HTTPException(status_code=404, detail="Equipment not found")
    return {"message": "Equipment deleted successfully"}
