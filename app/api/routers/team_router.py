from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from app.core.database import get_db
from app.core.security import get_current_user
from app.application.schemas.team_schema import TeamCreate, TeamUpdate, TeamRead
from app.application.services.team_service import TeamService
from app.domain.models.user_model import User
from app.domain.models.project_team_model import ProjectTeam
from app.domain.models.project_model import Project

router = APIRouter(prefix="/teams", tags=["Teams"])
service = TeamService()

@router.post("/", response_model=TeamRead, status_code=status.HTTP_201_CREATED)
def create_team(
    data: TeamCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return service.create_team(db, data)

@router.get("/", response_model=list[TeamRead])
def list_teams(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return service.get_all_teams(db)

@router.get("/{team_id}", response_model=TeamRead)
def get_team(
    team_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return service.get_team(db, team_id)

@router.put("/{team_id}", response_model=TeamRead)
def update_team(
    team_id: UUID,
    data: TeamUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return service.update_team(db, team_id, data)

@router.delete("/{team_id}")
def delete_team(
    team_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return service.delete_team(db, team_id)

@router.post("/{team_id}/assign_user/{user_id}")
def assign_user_to_team(
    team_id: UUID,
    user_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    team = db.query(ProjectTeam).filter(ProjectTeam.uuid == team_id).first()
    user = db.query(User).filter(User.uuid == user_id).first()
    if not team or not user:
        raise HTTPException(status_code=404, detail="User or Team not found")

    if user not in team.users:
        team.users.append(user)
        db.commit()
        db.refresh(team)

    return {"detail": f"User {user.email} assigned to team {team.uuid}"}


@router.delete("/{team_id}/remove_user/{user_id}")
def remove_user_from_team(
    team_id: UUID,
    user_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    team = db.query(ProjectTeam).filter(ProjectTeam.uuid == team_id).first()
    user = db.query(User).filter(User.uuid == user_id).first()
    if not team or not user:
        raise HTTPException(status_code=404, detail="User or Team not found")

    if user in team.users:
        team.users.remove(user)
        db.commit()
        db.refresh(team)

    return {"detail": f"User {user.email} removed from team {team.uuid}"}

@router.post("/{team_id}/assign_project/{project_id}")
def assign_project_to_team(
    team_id: UUID,
    project_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    team = db.query(ProjectTeam).filter(ProjectTeam.uuid == team_id).first()
    project = db.query(Project).filter(Project.uuid == project_id).first()
    if not team or not project:
        raise HTTPException(status_code=404, detail="Team or Project not found")

    if project not in team.projects:
        team.projects.append(project)
        db.commit()
        db.refresh(team)

    return {"detail": f"Project {project.name} assigned to team {team.uuid}"}


@router.delete("/{team_id}/remove_project/{project_id}")
def remove_project_from_team(
    team_id: UUID,
    project_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    team = db.query(ProjectTeam).filter(ProjectTeam.uuid == team_id).first()
    project = db.query(Project).filter(Project.uuid == project_id).first()
    if not team or not project:
        raise HTTPException(status_code=404, detail="Team or Project not found")

    if project in team.projects:
        team.projects.remove(project)
        db.commit()
        db.refresh(team)

    return {"detail": f"Project {project.name} removed from team {team.uuid}"}

