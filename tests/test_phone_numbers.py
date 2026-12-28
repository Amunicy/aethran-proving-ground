import pytest
from calc.phone_numbers import normalize_us_phone_number

def test_valid_formats():
    assert normalize_us_phone_number("(650) 253-0000") == "+16502530000"
    assert normalize_us_phone_number("650-253-0000") == "+16502530000"
    assert normalize_us_phone_number("+1 650 253 0000") == "+16502530000"

def test_invalid_raises():
    with pytest.raises(ValueError):
        normalize_us_phone_number("123-456-7890")  # invalid US
    with pytest.raises(ValueError):
        normalize_us_phone_number("not a number")
