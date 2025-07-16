from sqlalchemy.orm import Session
from typing import List, Optional

from app.schemas.activity.activity_schema import ActivityCreate, ActivityUpdate
from app.models.activity.activity_model import Activity
from app.repositories.activity.activity_repo import (
    create_activity, get_activity_by_id, get_all_activities,
    update_activity, delete_activity
)

def create_activity_service(activity: ActivityCreate, db: Session) -> Activity:
    return create_activity(activity, db)

def get_activity_by_id_service(activity_id: str, db: Session) -> Optional[Activity]:
    return get_activity_by_id(activity_id, db)

def get_all_activities_service(db: Session) -> List[Activity]:
    return get_all_activities(db)

def update_activity_service(activity_id: str, data: ActivityUpdate, db: Session) -> Optional[Activity]:
    return update_activity(activity_id, data, db)

def delete_activity_service(activity_id: str, db: Session) -> bool:
    return delete_activity(activity_id, db)
