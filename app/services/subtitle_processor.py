from app.services.srt_parser import parse_srt
from app.services.tokenizer import tokenize_text

def process_srt(path: str):

    subtitles = parse_srt(path)

    result = []

    for subtitle in subtitles:

        result.append({
            "start": subtitle["start"],
            "end": subtitle["end"],
            "tokens": tokenize_text(
                subtitle["text"]
            )
        })

    return result