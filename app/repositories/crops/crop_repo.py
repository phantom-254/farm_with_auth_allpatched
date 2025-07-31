from sqlalchemy.orm import Session
from app.models.crops.crop_model import Crop
from app.schemas.crops.crop_schema import CropUpdate


from datetime import datetime

def create_crop(db: Session, crop: Crop):
    db.add(crop)
    db.commit()
    db.refresh(crop)
    return crop

def get_all_crops(db: Session):
    return db.query(Crop).filter(Crop.is_deleted == False).all()

def get_crop_by_id(crop_id: str,db: Session):
    return db.query(Crop).filter(Crop.crop_id == crop_id, Crop.is_deleted == False).first()

def update_crop(db: Session, crop_id: str, crop_update: CropUpdate):
    crop = db.query(CropModel).filter(CropModel.crop_id == crop_id).first()
    if crop:
        for key, value in crop_update.dict(exclude_unset=True).items():
            setattr(crop, key, value)
        db.commit()
        db.refresh(crop)
    return crop

def delete_crop( crop_id: str,db: Session):
    crop = db.query(Crop).filter(Crop.crop_id == crop_id, Crop.is_deleted == False).first()
    if not crop:
        return None
    crop.is_deleted = True
    crop.deleted_at = datetime.utcnow()
    db.commit()
    db.refresh(crop)
    return crop

def restore_crop(db: Session, crop_id: str):
    crop = db.query(Crop).filter(Crop.crop_id == crop_id, Crop.is_deleted == True).first()
    if not crop:
        return None
    crop.is_deleted = False
    crop.deleted_at = None
    db.commit()
    db.refresh(crop)
    return crop


# TODO: Add update crop logic
def update_crop(db: Session, crop_id: int):
    crop = db.query(Crop).filter(Crop.crop_id == crop_id, Crop.is_deleted == True).first()
    
    return crop
