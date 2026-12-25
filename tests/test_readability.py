from calc.readability import flesch_reading_ease

def test_simple_sentence_easy_score():
    score = flesch_reading_ease("The cat sat on the mat.")
    assert 90 <= score <= 100

def test_convoluted_sentence_lower_score():
    simple = "The cat sat on the mat."
    hard = ("The cat, which was very fluffy and had been sitting on the "
            "mat for quite some time, decided to jump off and chase a "
            "mouse that had appeared suddenly.")
    assert flesch_reading_ease(hard) < flesch_reading_ease(simple)
