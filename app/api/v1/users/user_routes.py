from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.services.users.users_service import create_user, update_user, delete_user
from app.schemas.users.users_schema import UserCreate, UserUpdate, UserResponse
from app.db.session import get_db

router = APIRouter()

# user create
@router.post("/create-user", response_model=UserResponse)
def create_user_route(user: UserCreate, db: Session = Depends(get_db)):
    return create_user(user, db)

# user update with user id
@router.put("/update-user/{user_id}", response_model=UserResponse)
def update_user_route(user_id: int, user: UserUpdate, db: Session = Depends(get_db)):
    updated_user = update_user(user_id, user, db)
    if not updated_user:
        raise HTTPException(status_code=404, detail="User not found")
    return updated_user

# user delete
@router.delete("/users/{user_id}")
def delete_user_route(user_id: int, db: Session = Depends(get_db)):
    deleted = delete_user(user_id, db)
    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted successfully"}
