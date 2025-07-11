import datetime
from sqlalchemy import Column, Integer, String, DateTime, Boolean
from app.db.session import Base

class User(Base):
    __tablename__ = "users"
    # User Model
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True)
    email = Column(String(100), unique=True, index=True,nullable=False)
    password = Column(String(100))
    name = Column(String(100))
    role = Column(String(50))
    profile_picture = Column(String(255), nullable=True) 
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.datetime.now)
    updated_at = Column(DateTime, default=datetime.datetime.now)
    is_deleted = Column(Boolean, default=False)
    deleted_at = Column(DateTime, nullable=True)