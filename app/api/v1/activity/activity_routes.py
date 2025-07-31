from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.services.activity.activity_service import (
    create_activity, get_all_activities, get_activity_by_id,
    update_activity, delete_activity
)
from app.schemas.activity.activity_schema import (
    ActivityCreate, ActivityUpdate, ActivityResponse
)
from app.db.session import get_db

router = APIRouter(prefix="/activities")

@router.post("/activities", response_model=ActivityResponse)
def create_activity_route(activity: ActivityCreate, db: Session = Depends(get_db)):
    return create_activity(activity, db)

@router.get("/activities", response_model=List[ActivityResponse])
def get_all_activities_route(db: Session = Depends(get_db)):
    return get_all_activities(db)

@router.get("/activities/{activity_id}", response_model=ActivityResponse)
def get_activity_by_id_route(activity_id: str, db: Session = Depends(get_db)):
    activity = get_activity_by_id(activity_id, db)
    if not activity:
        raise HTTPException(status_code=404, detail="Activity not found")
    return activity

@router.put("/activities/{activity_id}", response_model=ActivityResponse)
def update_activity_route(activity_id: str, activity: ActivityUpdate, db: Session = Depends(get_db)):
    updated = update_activity(activity_id, activity, db)
    if not updated:
        raise HTTPException(status_code=404, detail="Activity not found")
    return updated

@router.delete("/activities/{activity_id}")
def delete_activity_route(activity_id: str, db: Session = Depends(get_db)):
    deleted = delete_activity(activity_id, db)
    if not deleted:
        raise HTTPException(status_code=404, detail="Activity not found")
    return {"message": "Activity deleted successfully"}
