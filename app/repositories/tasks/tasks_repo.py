from sqlalchemy.orm import Session
from app.models.tasks.task_model import Task
from app.schemas.tasks.tasks_schema import TaskCreate, TaskUpdate
from datetime import datetime

# Create task
def create_task(task: TaskCreate, db: Session):
    db_task = Task(
        task_id=task.task_id,
        activity_id=task.activity_id,
        assigned=task.assigned,
        status=task.status
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

# Get all active tasks
def get_all_tasks(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Task).filter(Task.is_deleted == False).offset(skip).limit(limit).all()

# Get task by ID
def get_task_by_id(task_id: int, db: Session):
    return db.query(Task).filter(Task.task_id == task_id, Task.is_deleted == False).first()

# Update task
def update_task(task_id: int, update_data: dict, db: Session):
    task = db.query(Task).filter(Task.task_id == task_id, Task.is_deleted == False).first()
    if not task:
        return None
    for key, value in update_data.items():
        if hasattr(task, key):
            setattr(task, key, value)
    db.commit()
    db.refresh(task)
    return task

# Soft delete task
def delete_task(db: Session, task_id: int):
    task = db.query(Task).filter(Task.task_id == task_id, Task.is_deleted == False).first()
    if not task:
        return None
    task.is_deleted = True
    task.deleted_at = datetime.utcnow()
    db.commit()
    db.refresh(task)
    return task

# Restore task
def restore_task(db: Session, task_id: int):
    task = db.query(Task).filter(Task.task_id == task_id, Task.is_deleted == True).first()
    if not task:
        return None
    task.is_deleted = False
    task.deleted_at = None
    db.commit()
    db.refresh(task)
    return task
