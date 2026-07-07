import pysrt

def parse_srt(path: str):

    subtitles = pysrt.open(path)

    result = []

    for item in subtitles:

        result.append({
            "start": str(item.start),
            "end": str(item.end),
            "text": item.text.replace("\n", " ")
        })

    return result