import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from app.core.config import settings  

DATABASE_URL = settings.DATABASE_URL 
#DATABASE_URL = "mysql+pymysql://root:81022sam@localhost:3306/farm_management"

engine = create_engine(DATABASE_URL) # type: ignore
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Instatiate get database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()