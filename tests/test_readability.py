from calc.readability import flesch_reading_ease

def test_simple_sentence_easy_score():
    score = flesch_reading_ease("The cat sat on the mat.")
    assert 90 <= score <= 100

def test_long_sentence_scores_lower():
    simple = "The cat sat on the mat."
    complex = "Notwithstanding the aforementioned considerations regarding the multifaceted nature of the subject matter under discussion, it is nevertheless important to recognize that further analysis may be warranted."
    assert flesch_reading_ease(complex) < flesch_reading_ease(simple)
