# app/application/schemas/user_schema.py
from pydantic import BaseModel, EmailStr, Field, validator
from uuid import UUID
from typing import Optional


class UserBase(BaseModel):
    email: EmailStr
    birth_year: Optional[int] = Field(None, ge=1900, le=2100)
    birth_place: Optional[str] = Field(None, max_length=100)


class UserCreate(UserBase):
    password: str = Field(..., min_length=8, max_length=100)

    @validator("password")
    def strong_password(cls, v):
        if not any(c.isdigit() for c in v):
            raise ValueError("Password must contain at least one digit")
        if not any(c.isupper() for c in v):
            raise ValueError("Password must contain at least one uppercase letter")
        return v


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    password: Optional[str] = Field(None, min_length=8, max_length=100)
    birth_year: Optional[int] = None
    birth_place: Optional[str] = None

    @validator("password")
    def strong_password(cls, v):
        if v is None:
            return v
        if not any(c.isdigit() for c in v):
            raise ValueError("Password must contain at least one digit")
        if not any(c.isupper() for c in v):
            raise ValueError("Password must contain at least one uppercase letter")
        return v


class UserRead(UserBase):
    uuid: UUID

    class Config:
        from_attributes = True 
