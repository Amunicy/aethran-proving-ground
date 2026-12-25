def flesch_reading_ease(text: str) -> float:
    import textstat
    return float(textstat.flesch_reading_ease(text))
