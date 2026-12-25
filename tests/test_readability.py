from calc.readability import flesch_reading_ease

def test_simple_sentence_easy_score():
    score = flesch_reading_ease("The cat sat on the mat.")
    assert 90 <= score <= 100

def test_long_sentence_lower_score():
    simple = flesch_reading_ease("The cat sat on the mat.")
    complex_ = flesch_reading_ease(
        "Notwithstanding the aforementioned considerations regarding the multifaceted and intricate nature of the subject matter under discussion, it is nevertheless imperative to acknowledge that further analysis is warranted."
    )
    assert complex_ < simple
