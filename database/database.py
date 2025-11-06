# database/database.py
from sqlmodel import create_engine
DATABASE_URL = "sqlite:///./database/hospital.db"
engine = create_engine(DATABASE_URL, echo=True)
