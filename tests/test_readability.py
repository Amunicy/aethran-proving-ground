from calc.readability import flesch_reading_ease

def test_simple_sentence():
    score = flesch_reading_ease("This sentence uses short words and is easy to read.")
    assert 90 <= score <= 100

def test_long_convoluted_sentence():
    simple = flesch_reading_ease("This sentence uses short words and is easy to read.")
    complex_text = "The intricate and multifaceted nature of the convoluted sentence structure, which encompasses numerous subordinate clauses and sophisticated vocabulary, inevitably results in a diminished Flesch Reading Ease score when compared to its simpler counterpart."
    complex_score = flesch_reading_ease(complex_text)
    assert complex_score < simple
