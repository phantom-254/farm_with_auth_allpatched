from sqlalchemy.orm import Session
from app.models.animals.animal_model import Animal
from datetime import datetime

def create_animal(db: Session, animal: Animal):
    db.add(animal)
    db.commit()
    db.refresh(animal)
    return animal

def get_all_animals(db: Session):
    return db.query(Animal).filter(Animal.is_deleted == False).all()

def get_animal_by_id(db: Session, animal_id: int):
    return db.query(Animal).filter(Animal.animal_id == animal_id, Animal.is_deleted == False).first()

def update_animal(db: Session, animal_id: int, update_data: dict):
    animal = db.query(Animal).filter(
        Animal.animal_id == animal_id,
        Animal.is_deleted == False
    ).first()

    if not animal:
        return None

    for key, value in update_data.items():
        if hasattr(animal, key):
            setattr(animal, key, value)

    db.commit()
    db.refresh(animal)
    return animal


def delete_animal(db: Session, animal_id: int):
    animal = db.query(Animal).filter(Animal.animal_id == animal_id, Animal.is_deleted == False).first()
    if not animal:
        return None
    animal.is_deleted = True
    animal.deleted_at = datetime.utcnow()
    db.commit()
    db.refresh(animal)
    return animal


