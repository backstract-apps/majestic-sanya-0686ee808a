

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d07f2e75f48a47eabee1b8fc0de006ae-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUwMzM4NTMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0ODQzLTA1MDEtN2M2MS04ODRkLWUwNjUzYzZlZmJhNyJdfSwicnciOnsibnMiOlsiMDE5ZDQ4NDMtMDUwMS03YzYxLTg4NGQtZTA2NTNjNmVmYmE3Il19fSwicmlkIjoiZTEyZDAzYWUtZWIyYi00M2UwLWFiNDEtNDRkMGVjNzUxOWU3In0.9z7Kd1TL3t40RFP_rGeZWuI-1zsUtMxvFPbhboNjuydSx_kWwpqrmKSYrqa43yti3SF5JhbDzdiI7wXW2dBTBw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

