import datetime
from sqlalchemy import Column, String, DateTime,Boolean
from app.db.session import Base

class Equipment(Base):
    __tablename__ = "equipment"

    equipment_id = Column(String(36), primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    purchase_date = Column(DateTime, nullable=False)
    status = Column(String(50), default="Available")
    created_at = Column(DateTime, default=datetime.datetime.now)
    updated_at = Column(DateTime, default=datetime.datetime.now, onupdate=datetime.datetime.now)
    is_deleted = Column(Boolean, default=False)
    deleted_at = Column(DateTime, nullable=True)

  