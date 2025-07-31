from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.services.crops.crop_service import (
    create_crop, get_all_crops, get_crop_by_id,
    update_crop, delete_crop
)
from app.schemas.crops.crop_schema import (
    CropCreate, CropUpdate, CropResponse
)
from app.db.session import get_db

router = APIRouter(prefix='/crops')

@router.post("/crops", response_model=CropResponse)
def create_crop_route(crop: CropCreate, db: Session = Depends(get_db)):
    return create_crop(crop, db)

@router.get("/crops", response_model=List[CropResponse])
def get_all_crops_route(db: Session = Depends(get_db)):
    return get_all_crops(db)

@router.get("/crops/{crop_id}", response_model=CropResponse)
def get_crop_by_id_route(crop_id: str, db: Session = Depends(get_db)):
    crop = get_crop_by_id(crop_id, db)
    if not crop:
        raise HTTPException(status_code=404, detail="Crop not found")
    return crop

@router.put("/crops/{crop_id}", response_model=CropResponse)
def update_crop_route(crop_id: str, crop: CropUpdate, db: Session = Depends(get_db)):
    updated = update_crop(crop_id, crop, db)
    if not updated:
        raise HTTPException(status_code=404, detail="Crop not found")
    return updated

@router.delete("/crops/{crop_id}")
def delete_crop_route(crop_id: str, db: Session = Depends(get_db)):
    deleted = delete_crop(crop_id, db)
    if not deleted:
        raise HTTPException(status_code=404, detail="Crop not found")
    return {"message": "Crop deleted successfully"}
