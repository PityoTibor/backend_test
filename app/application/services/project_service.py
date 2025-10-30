from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from uuid import UUID
from app.domain.models.project_model import Project
from app.application.repositories.project_repository import ProjectRepository
from app.application.schemas.project_schema import ProjectCreate, ProjectUpdate

class ProjectService:
    def __init__(self):
        self.repo = ProjectRepository()

    def create_project(self, db: Session, data: ProjectCreate):
        project = Project(**data.model_dump())
        return self.repo.create(db, project)

    def get_all_projects(self, db: Session):
        return self.repo.get_all(db)

    def get_project(self, db: Session, project_id: UUID):
        project = self.repo.get_by_id(db, project_id)
        if not project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"error": "Project not found", "project_id": str(project_id)})
        return project

    def update_project(self, db: Session, project_id: UUID, data: ProjectUpdate):
        project = self.repo.get_by_id(db, project_id)
        if not project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"error": "Project not found", "project_id": str(project_id)})
        return self.repo.update(db, project, data.model_dump())

    def delete_project(self, db: Session, project_id: UUID):
        project = self.repo.get_by_id(db, project_id)
        if not project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"error": "Project not found", "project_id": str(project_id)})
        self.repo.delete(db, project)
        return {"detail": "Project deleted"}
