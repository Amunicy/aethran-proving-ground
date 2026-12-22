from calc.stats import add, total, median


def test_add():
    assert add(2, 3) == 5


def test_total():
    assert total([1.0, 2.0, 3.0]) == 6.0


def test_median_odd():
    assert median([1.0, 3.0, 2.0]) == 2.0


def test_median_even():
    assert median([1.0, 2.0, 3.0, 4.0]) == 2.5


def test_median_empty():
    try:
        median([])
    except ValueError:
        pass
    else:
        assert False
