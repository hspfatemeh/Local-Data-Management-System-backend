from fastapi import APIRouter, Query
from app.services.dictionary import get_meaning

router = APIRouter(
    prefix="/dictionary",
    tags=["Dictionary"]
)


@router.get("")
def lookup(term: str = Query(...)):
    return {
        "term": term,
        "meanings": get_meaning(term)
    }