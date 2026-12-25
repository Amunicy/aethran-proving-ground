import calc.readability as r

def test_easy_text():
    score = r.flesch_reading_ease("The cat sat on the mat.")
    assert 90 <= score <= 100

def test_complex_text():
    score = r.flesch_reading_ease("Notwithstanding the aforementioned considerations pertaining to multifaceted interdependencies, the subsequent analysis reveals profound complexities.")
    assert score < 90
