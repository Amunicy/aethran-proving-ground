from calc.readability import flesch_reading_ease

def test_simple_sentence_easy_score():
    score = flesch_reading_ease("This is a simple sentence.")
    assert 80 <= score <= 100

def test_complex_sentence_lower_score():
    score_simple = flesch_reading_ease("This is a simple sentence.")
    score_complex = flesch_reading_ease("The intricate and multifaceted nature of the convoluted sentence structure renders comprehension substantially more arduous for the average reader.")
    assert score_complex < score_simple
