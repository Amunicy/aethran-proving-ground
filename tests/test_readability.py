from calc.readability import flesch_reading_ease

def test_simple_sentence_easy_score():
    score = flesch_reading_ease("The cat sat on the mat.")
    assert 90.0 <= score <= 100.0

def test_convoluted_sentence_lower_score():
    simple = flesch_reading_ease("The cat sat on the mat.")
    hard = flesch_reading_ease("Notwithstanding the aforementioned convoluted syntactic constructions and polysyllabic lexical items, the underlying proposition remains opaque.")
    assert hard < simple
