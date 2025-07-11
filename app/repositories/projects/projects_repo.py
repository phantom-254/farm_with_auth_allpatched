from sqlalchemy.orm import SessionLocal
from app.models.projects.project_model import Project
from app.schemas.projects.projects_schema import ProjectCreate, ProjectUpdate
import datetime
# Create project
def create_project(project: ProjectCreate, db: SessionLocal):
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

#  Get by ID
def get_project_by_id(project_id: int, db: SessionLocal):
    return db.query(Project).filter(Project.id == project_id).first()

# Get All Projects
def get_all_projects(db: SessionLocal, skip: int = 0, limit: int = 100):
    return db.query(Project).offset(skip).limit(limit).all()

# Update Project
def update_project(project_id: int, update_data: dict, db: SessionLocal):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        return None
    for key, value in update_data.items():
        setattr(project, key, value)
    db.commit()
    db.refresh(project)
    return project

# Delete Project
def delete_project(db: SessionLocal, project_id: int):
    project = db.query(Project).filter(Project.id == project_id, Project.is_deleted == False).first()
    if not project:
        return None
    project.is_deleted = True
    project.deleted_at = datetime.utcnow()  # Optional, helps with logs
    db.commit()
    db.refresh(project)
    return project

