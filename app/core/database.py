from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

import logging
logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)


engine = create_engine(settings.DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

from app.domain.models import (
    user_model,
    project_model,
    project_team_model,
    user_project_link,
    user_team_link,
    team_project_link,
)
