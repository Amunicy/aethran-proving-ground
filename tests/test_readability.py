import calc.readability as r
def test_easy_sentence():
    score = r.flesch_reading_ease("The cat sat on the mat.")
    assert 90 <= score <= 100
def test_convoluted_sentence():
    score = r.flesch_reading_ease("Notwithstanding the aforementioned considerations pertaining to the multifaceted and intricate nature of the subject matter under discussion, it is nevertheless imperative to acknowledge that further elucidation may be required.")
    assert score < 90
