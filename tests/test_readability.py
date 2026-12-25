import pytest
from calc.readability import flesch_reading_ease

def test_simple_sentence_easy_score():
    score = flesch_reading_ease("The cat sat on the mat.")
    assert 90 <= score <= 100

def test_long_sentence_lower_score():
    simple = flesch_reading_ease("The cat sat on the mat.")
    complex = flesch_reading_ease("Although the quick brown fox, which had been observed jumping over the lazy dog by several witnesses earlier that afternoon, proceeded to do so again in a highly convoluted manner involving multiple obstacles and distractions.")
    assert complex < simple
