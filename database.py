

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-36572a4fbe88487faef003e5c694d40d-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzgxMjk5NjUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWUwMGNlLTBhMDEtN2E0NS05YzljLTRhYzdmYWMxZDJlOCJdfSwicnciOnsibnMiOlsiMDE5ZTAwY2UtMGEwMS03YTQ1LTljOWMtNGFjN2ZhYzFkMmU4Il19fSwicmlkIjoiMGJjMTgyYjctNjc0Zi00OTc5LWIzZmEtZjBkZmFkNzRlMjM4In0.Ocw8YmvOTXutVrGfqbrEDRKCh4wYK__1qaanDLIzj7JyxL8-xieLyNnCxTKmIt9DnS1bboRMch4RbM1XBMF6Dg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

