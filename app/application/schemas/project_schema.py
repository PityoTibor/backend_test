from pydantic import BaseModel
from uuid import UUID
from typing import Optional, Any

class ProjectBase(BaseModel):
    name: str
    questionnaires: Optional[Any] = None

class ProjectCreate(ProjectBase):
    pass

class ProjectUpdate(ProjectBase):
    pass

class ProjectRead(ProjectBase):
    uuid: UUID

    class Config:
        from_attributes = True
