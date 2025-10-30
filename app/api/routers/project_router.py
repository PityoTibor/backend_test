from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from app.core.database import get_db
from app.application.services.project_service import ProjectService
from app.application.schemas.project_schema import ProjectCreate, ProjectRead, ProjectUpdate
from app.core.security import get_current_user
from app.domain.models.user_model import User
from app.domain.models.project_model import Project

router = APIRouter(prefix="/projects", tags=["Projects"])
service = ProjectService()

@router.post("/", response_model=ProjectRead, status_code=status.HTTP_201_CREATED)
def create_project(
    data: ProjectCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return service.create_project(db, data)

@router.get("/", response_model=list[ProjectRead])
def list_projects(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return service.get_all_projects(db)

@router.get("/{project_id}", response_model=ProjectRead)
def get_project(
    project_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return service.get_project(db, project_id)

@router.put("/{project_id}", response_model=ProjectRead)
def update_project(
    project_id: UUID,
    data: ProjectUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return service.update_project(db, project_id, data)

@router.delete("/{project_id}")
def delete_project(
    project_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return service.delete_project(db, project_id)

@router.post("/{project_id}/assign_user/{user_id}")
def assign_user_to_project(
    project_id: UUID,
    user_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    project = db.query(Project).filter(Project.uuid == project_id).first()
    user = db.query(User).filter(User.uuid == user_id).first()
    if not project or not user:
        raise HTTPException(status_code=404, detail="User or Project not found")

    if user not in project.users:
        project.users.append(user)
        db.commit()
        db.refresh(project)

    return {"detail": f"User {user.email} assigned to project {project.name}"}


@router.delete("/{project_id}/remove_user/{user_id}")
def remove_user_from_project(
    project_id: UUID,
    user_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    project = db.query(Project).filter(Project.uuid == project_id).first()
    user = db.query(User).filter(User.uuid == user_id).first()
    if not project or not user:
        raise HTTPException(status_code=404, detail="User or Project not found")

    if user in project.users:
        project.users.remove(user)
        db.commit()
        db.refresh(project)

    return {"detail": f"User {user.email} removed from project {project.name}"}
