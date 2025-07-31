# app/services/activity/activity_service.py

from sqlalchemy.orm import Session
from datetime import datetime
from typing import Dict

from app.repositories.activity import activity_repo  # Import module, not individual functions
from app.schemas.activity.activity_schema import ActivityCreate, ActivityUpdate


def create_activity(activity: ActivityCreate, db: Session):
    return activity_repo.create_activity(activity, db)


def get_all_activities(db: Session, skip: int = 0, limit: int = 100):
    return activity_repo.get_all_activities(db, skip, limit)


def get_activity_by_id(activity_id: str, db: Session):
    return activity_repo.get_activity_by_id(db, activity_id)


def update_activity(activity_id: str, update_data: Dict, db: Session):
    return activity_repo.update_activity(db, activity_id, update_data)


def delete_activity(activity_id: str, db: Session):
    return activity_repo.delete_activity(db, activity_id)
