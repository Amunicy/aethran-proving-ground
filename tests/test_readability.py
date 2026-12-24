import pytest
from calc.readability import flesch_reading_ease

def test_simple_sentence_score():
    text = "The cat sat on the mat."
    score = flesch_reading_ease(text)
    assert 90 <= score <= 100

def test_complex_sentence_lower_score():
    simple = "The cat sat on the mat."
    complex_text = "The quick brown fox jumps over the lazy dog while the cat sat on the mat and pondered the mysteries of the universe in a convoluted manner."
    simple_score = flesch_reading_ease(simple)
    complex_score = flesch_reading_ease(complex_text)
    assert complex_score < simple_score
