from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base


DATABASE_URL = (
    "postgresql://postgres:postgres@localhost:5432/podcast_db"
)


engine = create_engine(
    DATABASE_URL,
    echo=False
)


Base = declarative_base()