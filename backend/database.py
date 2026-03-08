# backend/database.py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./hospital.db"

# This is the engine you need
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

# This is for session creation
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

# Base class for models
Base = declarative_base()