from sqlalchemy import Column, String, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from app.core.database import Base
from app.domain.models.user_project_link import user_projects
from app.domain.models.team_project_link import team_projects

class Project(Base):
    __tablename__ = "projects"

    uuid = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    questionnaires = Column(JSON, nullable=True)

    users = relationship("User", secondary=user_projects, back_populates="projects")
    teams = relationship("ProjectTeam", secondary=team_projects, back_populates="projects")
