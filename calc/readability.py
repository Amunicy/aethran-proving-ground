import nltk
import textstat

try:
    nltk.data.find("corpora/cmudict")
except LookupError:
    nltk.download("cmudict", quiet=True)

def flesch_reading_ease(text: str) -> float:
    return float(textstat.flesch_reading_ease(text))
