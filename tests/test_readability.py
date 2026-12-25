import pytest
from calc.readability import flesch_reading_ease

def test_simple_sentence_easy_score():
    text = "The cat sat on the mat."
    score = flesch_reading_ease(text)
    assert 90 <= score <= 100

def test_complex_sentence_lower_score():
    text = "Notwithstanding the aforementioned considerations pertaining to the multifaceted interrelationships among the various constituent elements under examination, the ultimate conclusion remains elusive."
    simple = "The cat sat on the mat."
    assert flesch_reading_ease(text) < flesch_reading_ease(simple)
