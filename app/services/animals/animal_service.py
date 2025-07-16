from sqlalchemy.orm import Session
from typing import List, Optional

from app.schemas.animals.animal_schema import AnimalCreate, AnimalUpdate
from app.models.animals.animal_model import Animal
from app.repositories.animals.animal_repo import (
    create_animal, get_animal_by_id, get_all_animals,
    update_animal, delete_animal
)

def create_animal_service(animal: AnimalCreate, db: Session) -> Animal:
    return create_animal(animal, db)

def get_animal_by_id_service(animal_id: str, db: Session) -> Optional[Animal]:
    return get_animal_by_id(animal_id, db)

def get_all_animals_service(db: Session) -> List[Animal]:
    return get_all_animals(db)

def update_animal_service(animal_id: str, data: AnimalUpdate, db: Session) -> Optional[Animal]:
    return update_animal(animal_id, data, db)

def delete_animal_service(animal_id: str, db: Session) -> bool:
    return delete_animal(animal_id, db)
