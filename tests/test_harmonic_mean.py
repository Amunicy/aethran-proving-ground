import pytest
from calc import harmonic_mean

def test_harmonic_mean_empty():
    with pytest.raises(ValueError):
        harmonic_mean([])

def test_harmonic_mean_non_positive():
    with pytest.raises(ValueError):
        harmonic_mean([1, 0])
    with pytest.raises(ValueError):
        harmonic_mean([1, -1])

def test_harmonic_mean_valid():
    assert harmonic_mean([1, 2, 3]) == pytest.approx(1.63636363636)
    assert harmonic_mean([2, 2, 2]) == 2.0
