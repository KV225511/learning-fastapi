from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os
from pathlib import Path
load_dotenv(dotenv_path=Path(__file__).parent / ".env")

SQL_DATABASE_URL = os.getenv("SQL_DATABASE_URL")

if not SQL_DATABASE_URL:
    raise ValueError("SQL_DATABASE_URL not set. Check .env file and path.")


engine=create_engine(SQL_DATABASE_URL,connect_args={"check_same_thread":False})

SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base=declarative_base()


def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

