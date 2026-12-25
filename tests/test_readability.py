import pytest
from calc.readability import flesch_reading_ease

def test_simple_sentence_high_score():
    text = "This is a simple sentence."
    score = flesch_reading_ease(text)
    assert 90 <= score <= 100

def test_complex_sentence_lower_score():
    text = "The quick brown fox jumps over the lazy dog while the sun sets slowly behind the distant mountains and the birds sing melodiously in the trees."
    simple_text = "This is a simple sentence."
    complex_score = flesch_reading_ease(text)
    simple_score = flesch_reading_ease(simple_text)
    assert complex_score < simple_score
