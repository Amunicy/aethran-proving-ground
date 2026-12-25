import pytest
from calc.readability import flesch_reading_ease

def test_simple_sentence_high_score():
    text = "The cat sat on the mat."
    score = flesch_reading_ease(text)
    assert 90 <= score <= 100

def test_complex_sentence_lower_score():
    simple = "The cat sat on the mat."
    complex_text = "The feline creature, which had been previously observed in a state of repose upon the woven floor covering, subsequently arose and proceeded to relocate itself to an alternative position."
    simple_score = flesch_reading_ease(simple)
    complex_score = flesch_reading_ease(complex_text)
    assert complex_score < simple_score
