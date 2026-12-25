import pytest
from calc.readability import flesch_reading_ease

def test_flesch_reading_ease_simple():
    score = flesch_reading_ease("This is a simple sentence.")
    assert 90 <= score <= 100

def test_flesch_reading_ease_long():
    long_text = "This is a much longer and more complicated sentence that should result in a lower readability score because it contains more words and complex structures."
    score = flesch_reading_ease(long_text)
    assert score < 90
