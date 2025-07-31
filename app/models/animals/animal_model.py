from sqlalchemy import Column, Integer, String, Date, ForeignKey, Boolean, Text, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.session import Base

class Animal(Base):
    __tablename__ = "animals"

    animal_id = Column(String(36), primary_key=True, index=True)
    project_id = Column(String(36), ForeignKey("projects.project_id"))
    name = Column(String(100), nullable=True)
    species = Column(String(100), nullable=False)
    breed = Column(String(100), nullable=True)
    birth_date = Column(Date, nullable=True)
    health_status = Column(String(100), default="Healthy")
    status = Column(String(100), default="Active")  # e.g., Active, Sold, Dead
    notes = Column(Text, nullable=True)
    is_deleted = Column(Boolean, default=False)
    deleted_at = Column(DateTime, nullable=True)

    project = relationship("Project", back_populates="animals")
