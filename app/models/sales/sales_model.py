from sqlalchemy import Column,Boolean, String, Integer, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.session import Base

class Sale(Base):
    __tablename__ = "sales"

    sale_id = Column(String(36), primary_key=True, index=True) 
    project_id = Column(String(36), ForeignKey("projects.project_id"), nullable=False)
    item = Column(String(100), nullable=False)
    quantity = Column(Float, nullable=False)  
    unit_price = Column(Float, nullable=False)
    total_price = Column(Float, nullable=False)
    buyer_name = Column(String(100), nullable=True)
    sale_date = Column(DateTime, default=datetime.now)

    is_deleted = Column(Boolean, default=False)
    deleted_at = Column(DateTime, nullable=True)

   
    project = relationship("Project", back_populates="sales")
