import pytest
from calc.readability import flesch_reading_ease

def test_flesch_reading_ease_simple():
    score = flesch_reading_ease("This is a simple sentence.")
    assert 90 <= score <= 100

def test_flesch_reading_ease_complex():
    simple = flesch_reading_ease("This is a simple sentence.")
    complex_text = flesch_reading_ease("The quick brown fox jumps over the lazy dog while simultaneously contemplating the existential implications of its actions in a multifaceted and convoluted manner.")
    assert complex_text < simple
