from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.services.users.users_service import (
    create_user, update_user, delete_user,
    get_all_users, get_user_by_id
)
from app.schemas.users.users_schema import UserCreate, UserUpdate, UserResponse
from app.db.session import get_db

router = APIRouter(prefix="/users")

# Create user
@router.post("/create-user", response_model=UserResponse)
def create_user_route(user: UserCreate, db: Session = Depends(get_db)):
    return create_user(user, db)

# Get all users
@router.get("/get-all-users", response_model=List[UserResponse])
def get_all_users_route(db: Session = Depends(get_db)):
    return get_all_users(db)

# Get user by ID
@router.get("/get-user/{user_id}", response_model=UserResponse)
def get_user_by_id_route(user_id: int, db: Session = Depends(get_db)):
    user = get_user_by_id(user_id, db)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# Update user by ID
@router.put("/update-user/{user_id}", response_model=UserResponse)
def update_user_route(user_id: int, user: UserUpdate, db: Session = Depends(get_db)):
    updated_user = update_user(user_id, user, db)
    if not updated_user:
        raise HTTPException(status_code=404, detail="User not found")
    return updated_user

# Delete user by ID
@router.delete("/delete-user/{user_id}")
def delete_user_route(user_id: int, db: Session = Depends(get_db)):
    deleted = delete_user(user_id, db)
    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted successfully"}
