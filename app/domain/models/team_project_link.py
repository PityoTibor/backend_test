from sqlalchemy import Table, Column, ForeignKey, Index
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base

team_projects = Table(
    "team_projects",
    Base.metadata,
    Column("team_id",    UUID(as_uuid=True), ForeignKey("project_teams.uuid", ondelete="CASCADE"), primary_key=True),
    Column("project_id", UUID(as_uuid=True), ForeignKey("projects.uuid",      ondelete="CASCADE"), primary_key=True),
)

Index("ix_team_projects_team_id", team_projects.c.team_id)
Index("ix_team_projects_project_id", team_projects.c.project_id)
