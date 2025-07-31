from sqlalchemy.orm import Session
from app.models.projects.project_model import Project
from app.schemas.projects.projects_schema import ProjectCreate, ProjectUpdate
import datetime

# Create project
def create_project(project: ProjectCreate, db: Session):
    db_project = Project(
        name=project.name,
        type=project.type,
        status=project.status,
        start_date=project.start_date,
        budget=project.budget
    )
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

# Get by ID
def get_project_by_id(project_id: str, db: Session):
    return db.query(Project).filter(Project.project_id == project_id).first()

# Get All Projects
def get_all_projects(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Project).offset(skip).limit(limit).all()

# Update Project
def update_project(project_id: str, update_data: ProjectUpdate, db: Session):
    project = db.query(Project).filter(Project.project_id == project_id).first()
    if not project:
        return None
    for field, value in update_data.dict(exclude_unset=True).items():
        setattr(project, field, value)
    db.commit()
    db.refresh(project)
    return project

# Delete Project (soft delete)
def delete_project(project_id: str, db: Session):
    project = db.query(Project).filter(Project.project_id == project_id, Project.is_deleted == False).first()
    if not project:
        return None
    project.is_deleted = True
    project.deleted_at = datetime.datetime.utcnow()
    db.commit()
    db.refresh(project)
    return project
