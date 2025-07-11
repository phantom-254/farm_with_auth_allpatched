# Service logic for Users goes here

from app.repositories.users.users_repo import create_user as create_user_repo
from app.schemas.users.users_schema import UserCreate
from app.db.session import SessionLocal

def create_user(user: UserCreate, db: SessionLocal): # type: ignore
    return create_user_repo(user, db)


