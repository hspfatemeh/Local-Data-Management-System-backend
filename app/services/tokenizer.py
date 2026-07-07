import json
import spacy
from spacy.matcher import PhraseMatcher


nlp = spacy.load("en_core_web_sm")


with open("datasets/phrases.json", encoding="utf8") as f:
    phrase_data = json.load(f)


matcher = PhraseMatcher(
    nlp.vocab,
    attr="LOWER"
)


patterns = [
    nlp.make_doc(item["term"])
    for item in phrase_data
]


matcher.add(
    "PHRASES",
    patterns
)


def tokenize_text(text: str):

    doc = nlp(text)

    matches = matcher(doc)

    result = []

    used = set()



    for _, start, end in matches:

        span = doc[start:end]

        result.append({
            "text": span.text,
            "start": span.start,
            "end": span.end,
            "lemma": " ".join(
                token.lemma_.lower()
                for token in span
            ),
            "type": "phrase"
        })


        for i in range(start, end):
            used.add(i)



    for token in doc:

        if token.i in used:
            continue

        if token.is_space:
            continue


        result.append({
            "text": token.text,
            "start": token.i,
            "end": token.i + 1,
            "lemma": token.lemma_.lower(),
            "type": "word"
        })



    result.sort(
        key=lambda x: x["start"]
    )


    return result