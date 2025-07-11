import datetime
from sqlalchemy import Column, String, DateTime, Float, ForeignKey,Boolean
from app.db.session import Base

class Activity(Base):
    __tablename__ = "activities"

    activity_id = Column(String(36), primary_key=True, index=True)
    project_id = Column(String(36), ForeignKey("projects.project_id"), nullable=False)
    title = Column(String(100), nullable=False)
    date = Column(DateTime, nullable=False)
    notes = Column(String(500), nullable=True)
    cost = Column(Float, default=0.0)
    # attachments = Column(String(200), nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.now)
    updated_at = Column(DateTime, default=datetime.datetime.now, onupdate=datetime.datetime.now)
    is_deleted = Column(Boolean, default=False)
    deleted_at = Column(DateTime, nullable=True)


