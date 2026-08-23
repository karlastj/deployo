import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# 1. Automatski učitava lokalnu .env datoteku ako postoji
load_dotenv()

# Čitanje ENV varijabli koje će Docker proslijediti
DB_IP = os.getenv("DB_IP")
DB_USERNAME = os.getenv("DB_USERNAME")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME", "zzdata")

if not all([DB_IP, DB_USERNAME, DB_PASSWORD]):
    raise RuntimeError("Required environment variables for connecting to the database are missing! Please check your Docker configuration.")

DATABASE_URL = f"postgresql://{DB_USERNAME}:{DB_PASSWORD}@{DB_IP}:5432/{DB_NAME}"

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
