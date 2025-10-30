from sqlalchemy.orm import Session
from app.application.repositories.user_repository import UserRepository
from app.application.schemas.user_schema import UserCreate, UserUpdate
from app.domain.models.user_model import User
from app.core.security import hash_password
from fastapi import HTTPException, status

class UserService:
    def __init__(self):
        self.repo = UserRepository()

    def create_user(self, db: Session, user_in: UserCreate) -> User:
        existing = self.repo.get_by_email(db, user_in.email)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered."
            )

        hashed_pw = hash_password(user_in.password)
        user = User(
            email=user_in.email,
            password=hashed_pw,
            birth_year=user_in.birth_year,
            birth_place=user_in.birth_place,
        )

        return self.repo.create(db, user)

    def get_user(self, db: Session, user_id):
        user = self.repo.get_by_id(db, user_id)
        if not user:
            raise HTTPException(status_code=404, detail={"error": "User not found", "user_id": str(user_id)})
        return user

    def get_all_users(self, db: Session, skip=0, limit=100):
        return self.repo.get_all(db, skip, limit)
    
    def get_users(self, db: Session, limit: int = 10, offset: int = 0, birth_year: int | None = None):
        query = db.query(User)
        if birth_year is not None:
            query = query.filter(User.birth_year == birth_year)
        users = query.offset(offset).limit(limit).all()
        return users

    def update_user(self, db: Session, user_id, user_in: UserUpdate):
        user = self.repo.get_by_id(db, user_id)
        if not user:
            raise HTTPException(status_code=404, detail={"error": "User not found", "user_id": str(user_id)})

        updates = user_in.model_dump(exclude_unset=True)
        if "password" in updates:
            updates["password"] = hash_password(updates["password"])

        return self.repo.update(db, user, updates)

    def delete_user(self, db: Session, user_id):
        user = self.repo.get_by_id(db, user_id)
        if not user:
            raise HTTPException(status_code=404, detail={"error": "User not found", "user_id": str(user_id)})

        self.repo.delete(db, user)
        return {"detail": "User deleted successfully"}
