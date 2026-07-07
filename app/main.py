from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from app.database.connection import Base, engine
from app.routers import episodes
from app.routers import dictionary


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Podcast NLP System"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200"
    ],
    allow_credentials=True,
    allow_methods=[
        "*"
    ],
    allow_headers=[
        "*"
    ],
)


app.include_router(
    episodes.router
)
app.include_router(
    dictionary.router
)
@app.get("/")
async def root():
    return {
        "message": "API running"
    }