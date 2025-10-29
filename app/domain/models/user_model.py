from sqlalchemy import Column, String, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.database import Base
from app.domain.models.user_project_link import user_projects
from app.domain.models.user_team_link import user_teams
import uuid

class User(Base):
    __tablename__ = "users"

    uuid = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    birth_year = Column(Integer)
    birth_place = Column(String(255))

    projects = relationship("Project", secondary=user_projects, back_populates="users")
    teams = relationship("ProjectTeam", secondary=user_teams, back_populates="users")
