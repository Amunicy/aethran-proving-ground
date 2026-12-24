from calc.readability import flesch_reading_ease

def test_simple_english():
    score = flesch_reading_ease("This is a simple sentence.")
    assert 90 <= score <= 100

def test_complex_lower():
    simple = flesch_reading_ease("This is a simple sentence.")
    complex_text = "The intricate and multifaceted nature of the convoluted sentence structure, which incorporates numerous subordinate clauses and sophisticated vocabulary, inevitably results in a substantially reduced readability score when evaluated by standard linguistic metrics."
    complex_score = flesch_reading_ease(complex_text)
    assert complex_score < simple
