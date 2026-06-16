

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-369e64899f964349a72d32938166f363-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODE1OTIwNjksInAiOnsicm9hIjp7Im5zIjpbIjAxOWVjZjI5LThjMDEtNzFhMC1hNjlhLWJhZmVmMTNkNzI2ZiJdfSwicnciOnsibnMiOlsiMDE5ZWNmMjktOGMwMS03MWEwLWE2OWEtYmFmZWYxM2Q3MjZmIl19fSwicmlkIjoiYTI2MmU0MmEtZDk3MC00MmQxLWJlZTUtMzUyMWI2M2U3ZjU0In0.SPrC9pMi5BXvLwaX1Ci54iZoPKFtegO9-fY68uu6syfW5fGi5t-flFJEQKL0DI68nhiu1CpTW97m_Ulp5q2QAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

