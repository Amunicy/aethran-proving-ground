from textstat import flesch_reading_ease as _flesch_reading_ease

def flesch_reading_ease(text: str) -> float:
    return _flesch_reading_ease(text)
