from sqlalchemy import Column, Integer, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid

from app.core.database import Base
from app.domain.models.user_team_link import user_teams
from app.domain.models.team_project_link import team_projects

class ProjectTeam(Base):
    __tablename__ = "project_teams"

    uuid = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    team_size = Column(Integer, nullable=False)          # kötelező egész
    team_members = Column(JSON, nullable=True)           # opcionális JSON

    # Kapcsolatok kapcsolótáblákon át (many-to-many)
    users = relationship("User", secondary=user_teams, back_populates="teams")
    projects = relationship("Project", secondary=team_projects, back_populates="teams")
