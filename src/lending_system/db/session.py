from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from src.lending_system.db.config import settings

engine = create_engine(url= settings.db_url)
LocalSession = sessionmaker(bind= engine)

class Base(DeclarativeBase):
    pass

#Session Dependency injection
def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()