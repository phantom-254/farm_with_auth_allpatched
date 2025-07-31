from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.services.projects.projects_service import (
    create_project, get_all_projects, get_project_by_id,
    update_project, delete_project
)
from app.schemas.projects.projects_schema import (
    ProjectCreate, ProjectUpdate, ProjectResponse
)
from app.db.session import get_db

router = APIRouter(prefix="/projects")

@router.post("/projects", response_model=ProjectResponse)
def create_project_route(project: ProjectCreate, db: Session = Depends(get_db)):
    return create_project(project, db)

@router.get("/projects", response_model=List[ProjectResponse])
def get_all_projects_route(db: Session = Depends(get_db)):
    return get_all_projects(db)

@router.get("/projects/{project_id}", response_model=ProjectResponse)
def get_project_by_id_route(project_id: str, db: Session = Depends(get_db)):
    project = get_project_by_id(project_id, db)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@router.put("/projects/{project_id}", response_model=ProjectResponse)
def update_project_route(project_id: str, project: ProjectUpdate, db: Session = Depends(get_db)):
    updated = update_project(project_id, project, db)
    if not updated:
        raise HTTPException(status_code=404, detail="Project not found")
    return updated

@router.delete("/projects/{project_id}")
def delete_project_route(project_id: str, db: Session = Depends(get_db)):
    deleted = delete_project(project_id, db)
    if not deleted:
        raise HTTPException(status_code=404, detail="Project not found")
    return {"message": "Project deleted successfully"}
