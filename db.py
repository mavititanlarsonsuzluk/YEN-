# db.py
import os
from contextlib import contextmanager
from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

# .env yükle ve varsayılan URL'yi hazır tut
load_dotenv()
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://furkan:kemalselma1@localhost:5432/muhasebe_db"
)

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL bulunamadı.")

# Engine
engine = create_engine(
    DATABASE_URL,
    future=True,
    pool_pre_ping=True,
)

# ORM Base ve Session
Base = declarative_base()
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

@contextmanager
def session_scope():
    """
    with session_scope() as db:
        db.execute(...)
    """
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()

# FastAPI/Flask tarzı kullanım için generator
def get_db() -> Generator:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
