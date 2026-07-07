from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime
)

from datetime import datetime

from app.database.connection import Base



class Episode(Base):

    __tablename__ = "episodes"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    filename = Column(
        String,
        nullable=False
    )


    srt_path = Column(
        String,
        nullable=False
    )


    json_path = Column(
        String,
        nullable=False
    )


    status = Column(
        String,
        default="pending"
    )


    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )