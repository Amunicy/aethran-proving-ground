import pytest
from calc.readability import flesch_reading_ease

def test_simple_sentence_easy():
    score = flesch_reading_ease("The cat sat on the mat.")
    assert 90 <= score <= 100

def test_long_sentence_lower():
    simple = flesch_reading_ease("The cat sat on the mat.")
    complex = flesch_reading_ease("Notwithstanding the aforementioned considerations pertaining to the utilization of convoluted syntactic structures, the underlying semantic content remains comparatively accessible.")
    assert complex < simple
