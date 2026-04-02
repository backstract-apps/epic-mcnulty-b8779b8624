

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-90811c5bf2894dd7ab9ab1260278fa3f-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUxMzIyNTMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0ZTIwLThiMDEtNzQzMC04OGQzLTNhNTI0ZjMwN2I4YSJdfSwicnciOnsibnMiOlsiMDE5ZDRlMjAtOGIwMS03NDMwLTg4ZDMtM2E1MjRmMzA3YjhhIl19fSwicmlkIjoiNjU4ZDdmZWItOWI0NC00OWQ2LTlhYjUtMzVlZWQ0MmMwM2Q0In0.OwWrQZrxdVauN3UVj2iB-TyAVqYGsj8LU91_mDsbRYxN18lWdCMBE0Gqf34GSJEDH_CMOPHWYkMz7Pe38c47Dg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

