from calc.readability import flesch_reading_ease

def test_simple_sentence_high_score():
    score = flesch_reading_ease("The cat sat on the mat.")
    assert 100 <= score <= 120

def test_complex_sentence_lower_score():
    score_simple = flesch_reading_ease("The cat sat on the mat.")
    score_complex = flesch_reading_ease("Notwithstanding the aforementioned considerations, the utilization of convoluted syntactic structures invariably diminishes the accessibility of the textual content for the average reader.")
    assert score_complex < score_simple
