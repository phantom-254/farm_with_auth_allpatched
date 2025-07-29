from sqlalchemy.orm import Session
from app.models.crops.crop_model import Crop
from datetime import datetime

def create_crop(db: Session, crop: Crop):
    db.add(crop)
    db.commit()
    db.refresh(crop)
    return crop

def get_all_crops(db: Session):
    return db.query(Crop).filter(Crop.is_deleted == False).all()

def get_crop_by_id(db: Session, crop_id: int):
    return db.query(Crop).filter(Crop.crop_id == crop_id, Crop.is_deleted == False).first()

def delete_crop(db: Session, crop_id: int):
    crop = db.query(Crop).filter(Crop.crop_id == crop_id, Crop.is_deleted == False).first()
    if not crop:
        return None
    crop.is_deleted = True
    crop.deleted_at = datetime.utcnow()
    db.commit()
    db.refresh(crop)
    return crop

def restore_crop(db: Session, crop_id: int):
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
