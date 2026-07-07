from app.database.connection import Base, engine

from app.models.episode import Episode


def create_tables():

    Base.metadata.create_all(
        bind=engine
    )


if __name__ == "__main__":

    create_tables()

    print(
        "Database tables created"
    )