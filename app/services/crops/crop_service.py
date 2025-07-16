from sqlalchemy.orm import Session
from typing import List, Optional

from app.schemas.crops.crop_schema import CropCreate, CropUpdate
from app.models.crops.crop_model import Crop
from app.repositories.crops.crop_repo import (
    create_crop, get_crop_by_id, get_all_crops,
    update_crop, delete_crop
)

def create_crop_service(crop: CropCreate, db: Session) -> Crop:
    return create_crop(crop, db)

def get_crop_by_id_service(crop_id: str, db: Session) -> Optional[Crop]:
    return get_crop_by_id(crop_id, db)

def get_all_crops_service(db: Session) -> List[Crop]:
    return get_all_crops(db)

def update_crop_service(crop_id: str, data: CropUpdate, db: Session) -> Optional[Crop]:
    return update_crop(crop_id, data, db)

def delete_crop_service(crop_id: str, db: Session) -> bool:
    return delete_crop(crop_id, db)
