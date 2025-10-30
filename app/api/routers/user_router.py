from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from app.core.database import get_db
from app.application.services.user_service import UserService
from app.application.schemas.user_schema import UserCreate, UserUpdate, UserRead
from app.core.security import get_current_user
from typing import Optional
from fastapi import Query


router = APIRouter(prefix="/users", tags=["Users"])
service = UserService()

@router.post("/", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(user_in: UserCreate, db: Session = Depends(get_db)):
    return service.create_user(db, user_in)

@router.get("/", response_model=list[UserRead])
def list_users(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),  # 👈 VÉDELEM
):
    return service.get_all_users(db)

@router.get("/", response_model=list[UserRead])
def list_users(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
    limit: int = Query(10, ge=1, le=100, description="Maximum rekordok száma"),
    offset: int = Query(0, ge=0, description="Kihagyott rekordok száma"),
    birth_year: Optional[int] = Query(None, description="Szűrés születési év alapján"),
):
    return service.get_users(db, limit=limit, offset=offset, birth_year=birth_year)


@router.get("/{user_id}", response_model=UserRead)
def get_user(
    user_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),  # 👈 VÉDELEM
):
    return service.get_user(db, user_id)

@router.put("/{user_id}", response_model=UserRead)
def update_user(user_id: UUID, user_in: UserUpdate, db: Session = Depends(get_db)):
    return service.update_user(db, user_id, user_in)

@router.delete("/{user_id}")
def delete_user(user_id: UUID, db: Session = Depends(get_db)):
    return service.delete_user(db, user_id)
