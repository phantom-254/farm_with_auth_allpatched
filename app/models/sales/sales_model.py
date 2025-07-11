from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.session import Base

class Sale(Base):
    __tablename__ = "sales"

    sale_id = Column(String(36), primary_key=True, index=True)  # UUID or custom ID
    project_id = Column(String(36), ForeignKey("projects.project_id"), nullable=False)
    item = Column(String(100), nullable=False)
    quantity = Column(Float, nullable=False)  
    unit_price = Column(Float, nullable=False)
    total_price = Column(Float, nullable=False)
    buyer_name = Column(String(100), nullable=True)
    sale_date = Column(DateTime, default=datetime.now)

   
    project = relationship("Project", back_populates="sales")
