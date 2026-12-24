def flesch_reading_ease(text: str) -> float:
    import textstat
    return textstat.flesch_reading_ease(text)
