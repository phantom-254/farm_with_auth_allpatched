from app.db.session import engine
from app.db.session import Base

def init_db():
    Base.metadata.create_all(bind=engine)