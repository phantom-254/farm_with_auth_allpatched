import datetime
from sqlalchemy import Column, String, DateTime, ForeignKey,Boolean
from app.db.session import Base

class Task(Base):
    __tablename__ = "tasks"

    task_id = Column(String(36), primary_key=True, index=True)
    activity_id = Column(String(36), ForeignKey("activities.activity_id"), nullable=False)
    assigned = Column(String(100), nullable=False)
    status = Column(String(50), default="Pending")
    deadline = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.now)
    updated_at = Column(DateTime, default=datetime.datetime.now, onupdate=datetime.datetime.now)
    is_deleted = Column(Boolean, default=False)
    deleted_at = Column(DateTime, nullable=True)


