from calc.readability import flesch_reading_ease

def test_simple_sentence_high_score():
    score = flesch_reading_ease("The cat sat on the mat.")
    assert 90 <= score <= 100

def test_complex_sentence_lower_score():
    simple = flesch_reading_ease("The cat sat on the mat.")
    complex_text = flesch_reading_ease("The quick brown fox jumps over the lazy dog while simultaneously contemplating the existential implications of quantum mechanics in a post-modern society.")
    assert complex_text < simple
