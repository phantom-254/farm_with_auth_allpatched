from sqlalchemy.orm import Session
from typing import List, Optional

from app.schemas.tasks.tasks_schema import TaskCreate, TaskUpdate
from app.models.tasks.task_model import Task
from app.repositories.tasks.tasks_repo import (
    create_task, get_task_by_id, get_all_tasks,
    update_task, delete_task
)

def create_task_service(task: TaskCreate, db: Session) -> Task:
    return create_task(task, db)

def get_task_by_id_service(task_id: str, db: Session) -> Optional[Task]:
    return get_task_by_id(task_id, db)

def get_all_tasks_service(db: Session) -> List[Task]:
    return get_all_tasks(db)

def update_task_service(task_id: str, data: TaskUpdate, db: Session) -> Optional[Task]:
    return update_task(task_id, data, db)

def delete_task_service(task_id: str, db: Session) -> bool:
    return delete_task(task_id, db)
