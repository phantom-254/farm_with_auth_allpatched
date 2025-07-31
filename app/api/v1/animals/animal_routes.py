from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.services.animals.animal_service import (
    create_animal, get_all_animals, get_animal_by_id,
    update_animal, delete_animal
)
from app.schemas.animals.animal_schema import (
    AnimalCreate, AnimalUpdate, AnimalResponse
)
from app.db.session import get_db

router = APIRouter(prefix="/animals")

@router.post("/animals", response_model=AnimalResponse)
def create_animal_route(animal: AnimalCreate, db: Session = Depends(get_db)):
    return create_animal(animal, db)

@router.get("/animals", response_model=List[AnimalResponse])
def get_all_animals_route(db: Session = Depends(get_db)):
    return get_all_animals(db)

@router.get("/animals/{animal_id}", response_model=AnimalResponse)
def get_animal_by_id_route(animal_id: str, db: Session = Depends(get_db)):
    animal = get_animal_by_id(animal_id, db)
    if not animal:
        raise HTTPException(status_code=404, detail="Animal not found")
    return animal

@router.put("/animals/{animal_id}", response_model=AnimalResponse)
def update_animal_route(animal_id: str, animal: AnimalUpdate, db: Session = Depends(get_db)):
    updated = update_animal(animal_id, animal, db)
    if not updated:
        raise HTTPException(status_code=404, detail="Animal not found")
    return updated

@router.delete("/animals/{animal_id}")
def delete_animal_route(animal_id: str, db: Session = Depends(get_db)):
    deleted = delete_animal(animal_id, db)
    if not deleted:
        raise HTTPException(status_code=404, detail="Animal not found")
    return {"message": "Animal deleted successfully"}
