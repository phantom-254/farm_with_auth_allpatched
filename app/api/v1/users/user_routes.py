from fastapi import APIRouter, Depends
from app.services.users.users_service import create_user
from app.schemas.users.users_schema import UserCreate, UserResponse
from app.db.session import SessionLocal, get_db 

router = APIRouter()

@router.post("/create-user", response_model=UserResponse)
def create_user_route(user: UserCreate, db: SessionLocal = Depends(get_db)): # type: ignore
    return create_user(user, db)