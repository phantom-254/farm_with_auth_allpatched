from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.services.tasks.task_service import (
    create_task, get_all_tasks, get_task_by_id,
    update_task, delete_task
)
from app.schemas.tasks.tasks_schema import (
    TaskCreate, TaskUpdate, TaskResponse
)
from app.db.session import get_db

router = APIRouter(prefix="/tasks")

@router.post("/tasks", response_model=TaskResponse)
def create_task_route(task: TaskCreate, db: Session = Depends(get_db)):
    return create_task(task, db)

@router.get("/tasks", response_model=List[TaskResponse])
def get_all_tasks_route(db: Session = Depends(get_db)):
    return get_all_tasks(db)

@router.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task_by_id_route(task_id: str, db: Session = Depends(get_db)):
    task = get_task_by_id(task_id, db)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task_route(task_id: str, task: TaskUpdate, db: Session = Depends(get_db)):
    updated = update_task(task_id, task, db)
    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated

@router.delete("/tasks/{task_id}")
def delete_task_route(task_id: str, db: Session = Depends(get_db)):
    deleted = delete_task(task_id, db)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully"}
