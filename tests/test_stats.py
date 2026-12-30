from calc.stats import add, total, median, variance, stddev, mode, product, percentile, zscore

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

def test_variance_general():
    assert variance([4.0, 4.0, 4.0, 4.0, 8.0, 8.0, 8.0, 8.0]) == 4.0

def test_variance_single():
    assert variance([5.0]) == 0.0

def test_variance_empty():
    try:
        variance([])
    except ValueError:
        pass
    else:
        assert False

def test_stddev_example():
    assert stddev([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0]) == 2.0

def test_stddev_empty():
    try:
        stddev([])
    except ValueError:
        pass
    else:
        assert False

def test_stddev_single():
    assert stddev([42.0]) == 0.0

def test_mode_empty():
    try:
        mode([])
    except ValueError:
        pass
    else:
        assert False

def test_mode_single_value():
    assert mode([1.0]) == 1.0

def test_mode_tie_choose_smallest():
    assert mode([1.0, 2.0, 2.0, 1.0]) == 1.0

def test_mode_normal():
    assert mode([1.0, 2.0, 2.0, 3.0]) == 2.0


from calc.stats import range as calc_range

def test_range_positive():
    assert calc_range([1.0, 5.0, 3.0]) == 4.0
def test_range_negative():
    assert calc_range([-5.0, -1.0, -3.0]) == 4.0
def test_range_empty():
    try:
        calc_range([])
    except ValueError:
        pass
    else:
        assert False

def test_product_empty():
    assert product([]) == 1.0
def test_product_single():
    assert product([5.0]) == 5.0
def test_product_multiple():
    assert product([2.0, 3.0, 4.0]) == 24.0
def test_product_with_zero():
    assert product([2.0, 0.0, 5.0]) == 0.0
def test_product_negative():
    assert product([-2.0, 3.0]) == -6.0
def test_product_type_error():
    try:
        product([1, "a"])
    except TypeError:
        pass
    else:
        assert False

from calc.stats import clamp

def test_clamp_below():
    assert clamp(5.0, 1.0, 3.0) == 3.0
def test_clamp_above():
    assert clamp(0.5, 1.0, 3.0) == 1.0
def test_clamp_inside():
    assert clamp(2.0, 1.0, 3.0) == 2.0
def test_clamp_invalid_range():
    try:
        clamp(2.0, 3.0, 1.0)
    except ValueError:
        pass
    else:
        assert False

from calc.stats import sign

def test_sign_positive():
    assert sign(3.5) == 1
def test_sign_negative():
    assert sign(-2.0) == -1
def test_sign_zero():
    assert sign(0.0) == 0

from calc.stats import geometric_mean

def test_geometric_mean_basic():
    assert geometric_mean([2,2,2]) == 2.0

def test_geometric_mean_empty():
    try:
        geometric_mean([])
    except ValueError:
        pass
    else:
        assert False

def test_geometric_mean_nonpositive():
    try:
        geometric_mean([1,-2])
    except ValueError:
        pass
    else:
        assert False


def test_percentile_general():
    assert percentile([1.0, 2.0, 3.0, 4.0, 5.0], 50) == 3.0

def test_percentile_empty():
    try:
        percentile([], 50)
    except ValueError:
        pass
    else:
        assert False

def test_percentile_out_of_range():
    try:
        percentile([1.0, 2.0], 101)
    except ValueError:
        pass
    else:
        assert False

def test_percentile_interpolation():
    assert percentile([1.0, 3.0], 50) == 2.0
    assert percentile([1.0, 2.0, 3.0], 50) == 2.0
    # strict between, e.g. 25th of [1,3] -> 1.5
    assert percentile([1.0, 3.0], 25) == 1.5

def test_zscore_general():
    assert zscore([1.0, 2.0, 3.0], 2.0) == 0.0

def test_zscore_empty():
    try:
        zscore([], 0.0)
    except ValueError:
        pass
    else:
        assert False

def test_zscore_zero_variance():
    try:
        zscore([5.0, 5.0, 5.0], 5.0)
    except ValueError:
        pass
    else:
        assert False


from calc.stats import weighted_percentile


def test_percentile_methods_basic():
    values = [1.0, 3.0]
    assert percentile(values, 25) == 1.5
    assert percentile(values, 25, method="linear") == 1.5
    assert percentile(values, 25, method="lower") == 1.0
    assert percentile(values, 25, method="higher") == 3.0
    assert percentile(values, 25, method="nearest") == 1.0
    assert percentile(values, 25, method="midpoint") == 2.0


def test_percentile_nearest_half_rounds_up():
    assert percentile([1.0, 3.0], 50, method="nearest") == 3.0


def test_percentile_unknown_method():
    try:
        percentile([1.0, 2.0], 50, method="nope")
    except ValueError:
        pass
    else:
        assert False


def test_weighted_percentile_documented():
    values = [10.0, 20.0, 30.0]
    weights = [1.0, 1.0, 2.0]
    assert weighted_percentile(values, weights, 0) == 10.0
    assert weighted_percentile(values, weights, 25) == 10.0
    assert weighted_percentile(values, weights, 50) == 20.0
    assert weighted_percentile(values, weights, 75) == 30.0
    assert weighted_percentile(values, weights, 100) == 30.0


def test_weighted_percentile_zero_weight_endpoints():
    values = [5.0, 10.0, 20.0, 30.0]
    weights = [0.0, 1.0, 0.0, 2.0]
    # Zero-weight 5.0 and 20.0 contribute no mass; endpoints use positive weights only.
    assert weighted_percentile(values, weights, 0) == 10.0
    assert weighted_percentile(values, weights, 100) == 30.0
    # total_weight=3, q(25)=0.75 covered by 10; q(50)=1.5 covered by 30.
    assert weighted_percentile(values, weights, 25) == 10.0
    assert weighted_percentile(values, weights, 50) == 30.0


def test_weighted_percentile_length_mismatch():
    try:
        weighted_percentile([1.0, 2.0], [1.0], 50)
    except ValueError:
        pass
    else:
        assert False


def test_weighted_percentile_negative_weight():
    try:
        weighted_percentile([1.0, 2.0], [1.0, -0.5], 50)
    except ValueError:
        pass
    else:
        assert False


def test_weighted_percentile_all_zero_weights():
    try:
        weighted_percentile([1.0, 2.0], [0.0, 0.0], 50)
    except ValueError:
        pass
    else:
        assert False


def test_weighted_percentile_out_of_range_p():
    try:
        weighted_percentile([1.0, 2.0], [1.0, 1.0], -1)
    except ValueError:
        pass
    else:
        assert False
    try:
        weighted_percentile([1.0, 2.0], [1.0, 1.0], 101)
    except ValueError:
        pass
    else:
        assert False


def test_weighted_percentile_non_numeric_weight():
    try:
        weighted_percentile([1.0, 2.0], [1.0, "x"], 50)
    except TypeError:
        pass
    else:
        assert False
