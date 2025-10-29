from sqlalchemy import Table, Column, ForeignKey, Index
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base

user_projects = Table(
    "user_projects",
    Base.metadata,
    Column("user_id",    UUID(as_uuid=True), ForeignKey("users.uuid",    ondelete="CASCADE"), primary_key=True),
    Column("project_id", UUID(as_uuid=True), ForeignKey("projects.uuid", ondelete="CASCADE"), primary_key=True),
)

Index("ix_user_projects_user_id", user_projects.c.user_id)
Index("ix_user_projects_project_id", user_projects.c.project_id)
