import pytest
from calc.readability import flesch_reading_ease

def test_easy_sentence_high_score():
    text = "The cat sat on the mat."
    score = flesch_reading_ease(text)
    assert 90 <= score <= 100

def test_complex_sentence_lower_score():
    text = "The intricate and multifaceted nature of the phenomenon under investigation necessitates a comprehensive and systematic approach to its analysis and subsequent interpretation."
    easy = "The cat sat on the mat."
    score_complex = flesch_reading_ease(text)
    score_easy = flesch_reading_ease(easy)
    assert score_complex < score_easy