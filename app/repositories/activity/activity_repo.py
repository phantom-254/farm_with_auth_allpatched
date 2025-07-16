from sqlalchemy.orm import Session
from app.models.activity.activity_model import Activity 
from app.schemas.activity.activity_schema import ActivityCreate, ActivityUpdate
from datetime import datetime
from typing import Optional

# Create activity
def create_activity(activity: ActivityCreate, db: Session):
    db_activity = Activity(
        activity_id=activity.activity_id,
        project_id=activity.project_id,
        title=activity.title,
        date=activity.date,
        notes=activity.notes,
        cost=activity.cost
    )
    db.add(db_activity)
    db.commit()
    db.refresh(db_activity)
    return db_activity

# Get all (excluding soft-deleted)
def get_all_activities(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Activity).filter(Activity.is_deleted == False).offset(skip).limit(limit).all()

# Get by ID
def get_activity_by_id(db: Session, activity_id: int):
    return db.query(Activity).filter(Activity.activity_id == activity_id, Activity.is_deleted == False).first()

# Update/edit activity
def update_activity(db: Session, activity_id: int, update_data: dict):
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
def delete_activity(db: Session, activity_id: int):
    activity = db.query(Activity).filter(
        Activity.activity_id == activity_id,
        Activity.is_deleted == False
    ).first()
    
    if not activity:
        return None

    activity.is_deleted = True
    activity.deleted_at = datetime.utcnow()
    db.commit()
    db.refresh(activity)
    return activity
