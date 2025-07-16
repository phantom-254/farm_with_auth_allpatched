from sqlalchemy.orm import Session
from typing import List, Optional

from app.schemas.projects.projects_schema import ProjectCreate, ProjectUpdate
from app.models.projects.project_model import Project
from app.repositories.projects.projects_repo import (
    create_project, get_project_by_id, get_all_projects,
    update_project, delete_project
)

def create_project_service(project: ProjectCreate, db: Session) -> Project:
    return create_project(project, db)

def get_project_by_id_service(project_id: str, db: Session) -> Optional[Project]:
    return get_project_by_id(project_id, db)

def get_all_projects_service(db: Session) -> List[Project]:
    return get_all_projects(db)

def update_project_service(project_id: str, project_data: ProjectUpdate, db: Session) -> Optional[Project]:
    return update_project(project_id, project_data, db)

def delete_project_service(project_id: str, db: Session) -> bool:
    return delete_project(project_id, db)
