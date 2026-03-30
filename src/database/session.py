from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine
import redis
from src.core.config import settings

engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

redis_client = redis.from_url(settings.REDIS_URL, decode_responses=True)


def get_db():
    """
    Get a database session.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_redis():
    """
    Get a Redis client.
    """
    try:
        yield redis_client
    finally:
        pass
