from app.models.users.user_model import User
from app.schemas.users.users_schema import UserCreate
from app.db.session import SessionLocal
import datetime

def create_user(user: UserCreate, db:SessionLocal): 
    db_user = User(username=user.username, email=user.email, password=user.password,role=user.role, profile_picture=user.profile_picture)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_id(user_id: int, db: SessionLocal):
    return db.query(User).filter(User.id == user_id).first()

def get_all_users(db: SessionLocal, skip: int = 0, limit: int = 100):
    return db.query(User).offset(skip).limit(limit).all()

def get_users_by_role(role: str, db: SessionLocal):
    return db.query(User).filter(User.role.ilike(role)).all()

def update_user(db: SessionLocal, user_id: int, data: dict):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return None
    for key, value in data.items():
        setattr(user, key, value)
    db.commit()
    db.refresh(user)
    return user

def delete_user(db: SessionLocal, user_id: int):
    user = db.query(user).filter(user.id == user_id, user.is_deleted == False).first()
    if not user:
        return None
    user.is_deleted = True
    user.deleted_at = datetime.utcnow()  # Optional, helps with logs
    db.commit()
    db.refresh(user)
    return user
