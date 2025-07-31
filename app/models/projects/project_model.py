import datetime
from sqlalchemy import Column, String, DateTime, Float,Boolean
from sqlalchemy.dialects.mysql import VARCHAR
from app.db.session import Base
from uuid import uuid4
from sqlalchemy.orm import relationship


class Project(Base):
    __tablename__ = "projects"

    project_id = Column(String(36), primary_key=True, index=True ,default=lambda: str(uuid4()))  # UUID or custom ID
    name = Column(String(100), nullable=False)
    type = Column(String(50), nullable=False)
    status = Column(String(50), default="Active", nullable=False)
    start_date = Column(DateTime, nullable=False)
    budget = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.now)
    updated_at = Column(DateTime, default=datetime.datetime.now, onupdate=datetime.datetime.now)
    is_deleted = Column(Boolean, default=False)
    deleted_at = Column(DateTime, nullable=True)

    # Define relationships
    sales = relationship("Sale", back_populates="project", cascade="all, delete")
    animals = relationship("Animal", back_populates="project")
    crops = relationship("Crop", back_populates="project")



   
