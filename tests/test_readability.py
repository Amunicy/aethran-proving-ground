from calc.readability import flesch_reading_ease

def test_simple_sentence_easy_score():
    score = flesch_reading_ease("The cat sat on the mat.")
    assert 90 <= score <= 100

def test_complex_sentence_lower_score():
    simple = flesch_reading_ease("The cat sat on the mat.")
    complex_text = flesch_reading_ease("Notwithstanding the aforementioned considerations pertaining to the utilization of multifarious lexical constructs, the subsequent proposition evinces a markedly diminished accessibility metric.")
    assert complex_text < simple
