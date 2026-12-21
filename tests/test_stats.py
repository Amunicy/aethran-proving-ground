from calc.stats import add, total


def test_add():
    assert add(2, 3) == 5


def test_total():
    assert total([1.0, 2.0, 3.0]) == 6.0
