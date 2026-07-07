from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

import os
import json
import uuid

from app.database.session import get_db
from app.models.episode import Episode

from app.services.subtitle_processor import process_srt

router = APIRouter(
    prefix="/episodes",
    tags=["Episodes"]
)

# -------------------------
# Directories
# -------------------------

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

SRT_DIR = os.path.join(
    BASE_DIR,
    "storage",
    "srt"
)

PARSED_DIR = os.path.join(
    BASE_DIR,
    "storage",
    "parsed"
)

os.makedirs(SRT_DIR, exist_ok=True)
os.makedirs(PARSED_DIR, exist_ok=True)

# -------------------------
# Upload SRT
# -------------------------

@router.post("/upload")
async def upload_srt(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is missing"
        )

    if not file.filename.lower().endswith(".srt"):
        raise HTTPException(
            status_code=400,
            detail="Only .srt files are allowed"
        )

    unique_id = str(uuid.uuid4())

    # save original srt

    srt_filename = f"{unique_id}.srt"

    srt_path = os.path.join(
        SRT_DIR,
        srt_filename
    )

    content = await file.read()

    with open(srt_path, "wb") as f:
        f.write(content)

    try:

        subtitles = process_srt(
            srt_path
        )

    except Exception as ex:

        raise HTTPException(
            status_code=500,
            detail=f"SRT processing failed: {str(ex)}"
        )

    # save parsed json

    json_filename = f"{unique_id}.json"

    json_path = os.path.join(
        PARSED_DIR,
        json_filename
    )

    with open(
        json_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            subtitles,
            f,
            ensure_ascii=False,
            indent=2
        )

    episode = Episode(
        filename=file.filename,
        srt_path=srt_path,
        json_path=json_path,
        status="done"
    )

    db.add(episode)

    db.commit()

    db.refresh(episode)

    return {
        "id": episode.id,
        "status": episode.status,
        "subtitles": subtitles
    }


# -------------------------
# Get Parsed Episode
# -------------------------

@router.get("/{episode_id}")
def get_episode(
    episode_id: int,
    db: Session = Depends(get_db)
):

    episode = (
        db.query(Episode)
        .filter(Episode.id == episode_id)
        .first()
    )

    if not episode:

        raise HTTPException(
            status_code=404,
            detail="Episode not found"
        )

    if not os.path.exists(
        episode.json_path
    ):

        raise HTTPException(
            status_code=404,
            detail="Parsed file not found"
        )

    with open(
        episode.json_path,
        "r",
        encoding="utf-8"
    ) as f:

        subtitles = json.load(f)

    return {
        "id": episode.id,
        "filename": episode.filename,
        "status": episode.status,
        "subtitles": subtitles
    }


# -------------------------
# List Episodes
# -------------------------

@router.get("/")
def get_episodes(
    db: Session = Depends(get_db)
):

    episodes = (
        db.query(Episode)
        .order_by(Episode.id.desc())
        .all()
    )

    return [
        {
            "id": item.id,
            "filename": item.filename,
            "status": item.status
        }
        for item in episodes
    ]