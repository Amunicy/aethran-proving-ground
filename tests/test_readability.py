from calc.readability import flesch_reading_ease

def test_simple_sentence_easy_score():
    score = flesch_reading_ease("The cat sat on the mat.")
    assert score > 100.0

def test_long_sentence_lower_score():
    simple = flesch_reading_ease("The cat sat on the mat.")
    hard = flesch_reading_ease("The convoluted and unnecessarily protracted sentence structure employed by the author served to obfuscate the otherwise straightforward meaning.")
    assert hard < simple
