from app.models.users.user_model import User
from app.schemas.users.users_schema import UserCreate
from app.db.session import SessionLocal

def create_user(user: UserCreate, db: SessionLocal): # type: ignore
    db_user = User(username=user.username, email=user.email, password=user.password, name=user.name, role=user.role)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user