from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from uuid import UUID

from app.domain.models.project_team_model import ProjectTeam
from app.application.repositories.team_repository import TeamRepository
from app.application.schemas.team_schema import TeamCreate, TeamUpdate

class TeamService:
    def __init__(self):
        self.repo = TeamRepository()

    def create_team(self, db: Session, data: TeamCreate):
        team = ProjectTeam(**data.model_dump())
        return self.repo.create(db, team)

    def get_all_teams(self, db: Session):
        return self.repo.get_all(db)

    def get_team(self, db: Session, team_id: UUID):
        team = self.repo.get_by_id(db, team_id)
        if not team:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"error": "Team not found", "team_id": str(team_id)})
        return team

    def update_team(self, db: Session, team_id: UUID, data: TeamUpdate):
        team = self.repo.get_by_id(db, team_id)
        if not team:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"error": "Team not found", "team_id": str(team_id)})
        return self.repo.update(db, team, data.model_dump())

    def delete_team(self, db: Session, team_id: UUID):
        team = self.repo.get_by_id(db, team_id)
        if not team:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"error": "Team not found", "team_id": str(team_id)})
        self.repo.delete(db, team)
        return {"detail": "Team deleted"}
