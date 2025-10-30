from pydantic import BaseModel, Field
from uuid import UUID
from typing import Optional, Any

class TeamBase(BaseModel):
    team_size: int = Field(..., ge=1, description="A csapat létszáma (>=1)")
    team_members: Optional[Any] = Field(
        None,
        description="something",
        example=[{"user_id": "uuid", "role": "developer"}]
    )

class TeamCreate(TeamBase):
    pass

class TeamUpdate(TeamBase):
    pass

class TeamRead(TeamBase):
    uuid: UUID

    class Config:
        from_attributes = True
