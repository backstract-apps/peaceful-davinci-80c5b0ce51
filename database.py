

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-830832c224454074aef9c6e997e74d17-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzA3OTM0NDMsInAiOnsicm9hIjp7Im5zIjpbIjA3NGFmNGZkLTEwMDctNDVlYi1hYzE4LTk1MDEwMjdiM2Y4YSJdfSwicnciOnsibnMiOlsiMDc0YWY0ZmQtMTAwNy00NWViLWFjMTgtOTUwMTAyN2IzZjhhIl19fSwicmlkIjoiZTRhOGNlNjEtZWI4Zi00Y2FlLWE0ZDAtZTY2NTgzMGM3NmIzIn0.CGCDoNjHr5-5asf0R5RuJ6GjJfdxAqSSofura-H8JWu-MVDu8yQhUyCO9DAdIWIYoZuwPpYCBlUETSZCgVMaDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

