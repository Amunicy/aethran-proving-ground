from calc.readability import flesch_reading_ease

def test_simple_sentence_high_score():
    score = flesch_reading_ease("The cat sat on the mat.")
    assert 90 <= score <= 100

def test_complex_sentence_lower_score():
    simple = flesch_reading_ease("The cat sat on the mat.")
    complex_text = flesch_reading_ease("The quick brown fox jumps over the lazy dog while the cat sat on the mat and contemplated the meaning of life in a convoluted manner.")
    assert complex_text < simple
