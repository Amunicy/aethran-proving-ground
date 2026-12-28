from datetime import date
from calc.business_days import add_us_business_days

def test_forward_independence_day_observed():
    assert add_us_business_days(date(2026, 7, 2), 1) == date(2026, 7, 6)

def test_backward_independence_day_observed():
    assert add_us_business_days(date(2026, 7, 6), -1) == date(2026, 7, 2)

def test_forward_mlk_day():
    assert add_us_business_days(date(2026, 1, 16), 1) == date(2026, 1, 20)

def test_backward_mlk_day():
    assert add_us_business_days(date(2026, 1, 20), -1) == date(2026, 1, 16)

def test_forward_christmas_observed():
    assert add_us_business_days(date(2026, 12, 24), 1) == date(2026, 12, 28)

def test_zero_count():
    d = date(2026, 7, 2)
    assert add_us_business_days(d, 0) == d
