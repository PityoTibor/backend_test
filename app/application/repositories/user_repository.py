# app/application/repositories/user_repository.py
from sqlalchemy.orm import Session
from app.domain.models.user_model import User
from uuid import UUID

class UserRepository:
    def get_by_id(self, db: Session, user_id: UUID):
        return db.query(User).filter(User.uuid == user_id).first()

    def get_by_email(self, db: Session, email: str):
        return db.query(User).filter(User.email == email).first()

    def get_all(self, db: Session, skip: int = 0, limit: int = 100):
        return db.query(User).offset(skip).limit(limit).all()

    def create(self, db: Session, user: User):
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    def update(self, db: Session, user: User, updates: dict):
        for key, value in updates.items():
            setattr(user, key, value)
        db.commit()
        db.refresh(user)
        return user

    def delete(self, db: Session, user: User):
        db.delete(user)
        db.commit()
