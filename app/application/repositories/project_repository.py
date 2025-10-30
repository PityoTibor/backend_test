from sqlalchemy.orm import Session
from app.domain.models.project_model import Project
from uuid import UUID

class ProjectRepository:
    def get_all(self, db: Session):
        return db.query(Project).all()

    def get_by_id(self, db: Session, project_id: UUID):
        return db.query(Project).filter(Project.uuid == project_id).first()

    def create(self, db: Session, project: Project):
        db.add(project)
        db.commit()
        db.refresh(project)
        return project

    def update(self, db: Session, project: Project, updates: dict):
        for key, value in updates.items():
            setattr(project, key, value)
        db.commit()
        db.refresh(project)
        return project

    def delete(self, db: Session, project: Project):
        db.delete(project)
        db.commit()
