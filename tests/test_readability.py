import pytest
from calc.readability import flesch_reading_ease

def test_flesch_reading_ease_simple():
    score = flesch_reading_ease("This is a simple sentence.")
    assert 90 <= score <= 100

def test_flesch_reading_ease_complex():
    simple = flesch_reading_ease("This is a simple sentence.")
    complex_score = flesch_reading_ease("The intricate and convoluted nature of the extraordinarily lengthy and multifaceted sentence structure renders comprehension exceedingly arduous for the average reader.")
    assert complex_score < simple
