from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from typing import Annotated
from fastapi import Depends
import urllib
from app.config import DB_USER, DB_PASSWORD, DB_SERVER, DB_NAME

#  IMPORTANTE: encodear password y params
params = urllib.parse.quote_plus(
    f"DRIVER=ODBC Driver 18 for SQL Server;"
    f"SERVER={DB_SERVER};"
    f"DATABASE={DB_NAME};"
    f"UID={DB_USER};"
    f"PWD={DB_PASSWORD};"
    f"TrustServerCertificate=yes;"
)

SQLALCHEMY_DATABASE_URL = f"mssql+pyodbc:///?odbc_connect={params}"

#  Engine
engine = create_engine(SQLALCHEMY_DATABASE_URL, echo=False, future=True)

#  Session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

#  Base para modelos
Base = declarative_base()


#  Dependency para FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


DB_DEPENDENCY = Annotated[Session, Depends(get_db)]
