from sqlalchemy import Table, Column, ForeignKey, Index
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base

user_teams = Table(
    "user_teams",
    Base.metadata,
    Column("user_id", UUID(as_uuid=True), ForeignKey("users.uuid",         ondelete="CASCADE"), primary_key=True),
    Column("team_id", UUID(as_uuid=True), ForeignKey("project_teams.uuid", ondelete="CASCADE"), primary_key=True),
)

Index("ix_user_teams_user_id", user_teams.c.user_id)
Index("ix_user_teams_team_id", user_teams.c.team_id)
