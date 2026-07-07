import json
import os


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)


DATASET_DIR = os.path.join(
    BASE_DIR,
    "datasets"
)


WORDS_PATH = os.path.join(
    DATASET_DIR,
    "words.json"
)


PHRASES_PATH = os.path.join(
    DATASET_DIR,
    "phrases.json"
)



with open(
    WORDS_PATH,
    encoding="utf-8"
) as f:

    words = json.load(f)


with open(
    PHRASES_PATH,
    encoding="utf-8"
) as f:

    phrases = json.load(f)



word_dictionary = {}

for item in words:

    term = (
        item["term"]
        .lower()
        .strip()
    )

    word_dictionary[term] = (
        item.get("meanings", [])
    )



phrase_dictionary = {}

for item in phrases:

    term = (
        item["term"]
        .lower()
        .strip()
    )

    phrase_dictionary[term] = (
        item.get("meanings", [])
    )



def get_meaning(term: str):

    key = (
        term
        .lower()
        .strip()
    )

    return (
        phrase_dictionary.get(key)
        or word_dictionary.get(key)
        or []
    )