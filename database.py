

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-4d9e06ab6dbf4cdc9541a6b8facfc5fb-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzE4NDAwNTAsInAiOnsicm9hIjp7Im5zIjpbImYyNTkyNmVjLTkwM2UtNDY2OC1iMmZiLWZiMDczOWNjNDFjMiJdfSwicnciOnsibnMiOlsiZjI1OTI2ZWMtOTAzZS00NjY4LWIyZmItZmIwNzM5Y2M0MWMyIl19fSwicmlkIjoiNDY0MDY5N2YtNzMzZS00ZDIwLWFjYWMtYjFjYzRjMTljYmY3In0.1FWfv9tSlEzVw1M_04xODcgRp1VPBp6JlYNnCP1RUdN7lPOvdpSRYBSO2Fmdh97auFnm0FuOl2-Bh-8X2T0mBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

