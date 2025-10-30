from sqlalchemy.orm import Session
from app.domain.models.project_team_model import ProjectTeam
from uuid import UUID

class TeamRepository:
    def get_all(self, db: Session):
        return db.query(ProjectTeam).all()

    def get_by_id(self, db: Session, team_id: UUID):
        return db.query(ProjectTeam).filter(ProjectTeam.uuid == team_id).first()

    def create(self, db: Session, team: ProjectTeam):
        db.add(team)
        db.commit()
        db.refresh(team)
        return team

    def update(self, db: Session, team: ProjectTeam, updates: dict):
        for key, value in updates.items():
            setattr(team, key, value)
        db.commit()
        db.refresh(team)
        return team

    def delete(self, db: Session, team: ProjectTeam):
        db.delete(team)
        db.commit()
