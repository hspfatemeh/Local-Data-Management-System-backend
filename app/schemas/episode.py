from pydantic import BaseModel


class TokenResponse(BaseModel):
    text: str
    lemma: str
    type: str


class SubtitleResponse(BaseModel):
    start: str
    end: str
    tokens: list[TokenResponse]



class EpisodeUploadResponse(BaseModel):
    id: int
    status: str
    subtitles: list[SubtitleResponse]

class DictionaryResponse(BaseModel):
    term: str
    meanings: list[str]