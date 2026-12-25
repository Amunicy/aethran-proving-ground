from textstat import flesch_reading_ease as _fre

def flesch_reading_ease(text: str) -> float:
    return float(_fre(text))
