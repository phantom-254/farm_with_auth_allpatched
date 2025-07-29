from sqlalchemy.orm import Session
from typing import List, Optional

from app.schemas.yields.yields_schema import YieldCreate, YieldUpdate
from app.models.yields.yield_model import Yield
from app.repositories.yields.yields_repo import (
    create_yieldd, get_yield_by_id, get_all_yields,
    update_yield, delete_yield
)

def create_yield_service(yield_: YieldCreate, db: Session) -> Yield:
    return create_yields(yield_, db)

def get_yield_by_id_service(yield_id: str, db: Session) -> Optional[Yield]:
    return get_yield_by_id(yield_id, db)

def get_all_yields_service(db: Session) -> List[Yield]:
    return get_all_yields(db)

def update_yield_service(yield_id: str, data: YieldUpdate, db: Session) -> Optional[Yield]:
    return update_yield(yield_id, data, db)

def delete_yield_service(yield_id: str, db: Session) -> bool:
    return delete_yield(yield_id, db)

