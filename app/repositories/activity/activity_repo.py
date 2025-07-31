from sqlalchemy.orm import Session
from app.models.activity.activity_model import Activity
from datetime import datetime
from typing import List, Optional

# Create activity
def create_activity(db: Session, activity_data: dict):
    db_activity = Activity(**activity_data)
    db.add(db_activity)
    db.commit()
    db.refresh(db_activity)
    return db_activity

# Get all (excluding soft-deleted)
def get_all_activities(db: Session, skip: int = 0, limit: int = 100) -> List[Activity]:
    return db.query(Activity).filter(Activity.is_deleted == False).offset(skip).limit(limit).all()

# Get by ID
def get_activity_by_id(db: Session, activity_id: str) -> Optional[Activity]:
    return db.query(Activity).filter(Activity.activity_id == activity_id, Activity.is_deleted == False).first()

# Update activity
def update_activity(db: Session, activity_id: str, update_data: dict) -> Optional[Activity]:
    activity = db.query(Activity).filter(Activity.activity_id == activity_id, Activity.is_deleted == False).first()
    if not activity:
        return None

    for key, value in update_data.items():
        if hasattr(activity, key):
            setattr(activity, key, value)

    db.commit()
    db.refresh(activity)
    return activity

# Soft delete activity
def delete_activity(db: Session, activity_id: str) -> Optional[Activity]:
    activity = db.query(Activity).filter(Activity.activity_id == activity_id, Activity.is_deleted == False).first()
    if not activity:
        return None

    activity.is_deleted = True
    activity.deleted_at = datetime.utcnow()
    db.commit()
    db.refresh(activity)
    return activity
