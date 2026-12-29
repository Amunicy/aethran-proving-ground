import math
from collections import Counter

__all__ = ["add", "total", "median", "variance", "stddev", "mode", "range", "product", "sign", "percentile", "weighted_percentile", "zscore"]

def add(a: float, b: float) -> float:
    return a + b

def total(values: list[float]) -> float:
    return sum(values)

def median(values: list[float]) -> float:
    """Return median of numeric list, handles empty, even/odd."""
    if not values:
        raise ValueError("median of empty list")
    sorted_values = sorted(values)
    n = len(sorted_values)
    mid = n // 2
    if n % 2 == 1:
        return sorted_values[mid]
    else:
        return (sorted_values[mid - 1] + sorted_values[mid]) / 2

def variance(values: list[float]) -> float:
    if not values:
        raise ValueError("variance of empty list")
    if len(values) == 1:
        return 0.0
    mean = sum(values) / len(values)
    sq_devs = [(x - mean) ** 2 for x in values]
    return sum(sq_devs) / len(values)

def stddev(values: list[float]) -> float:
    if not values:
        raise ValueError("stddev of empty list")
    return math.sqrt(variance(values))

def mode(values: list[float]) -> float:
    if not values:
        raise ValueError("mode of empty list")
    counts = Counter(values)
    max_count = max(counts.values())
    candidates = [val for val, cnt in counts.items() if cnt == max_count]
    return min(candidates)

def range(nums: list[float]) -> float:
    if not nums:
        raise ValueError("range of empty list")
    return max(nums) - min(nums)

def product(numbers: list[float]) -> float:
    if not numbers:
        return 1.0
    result = 1.0
    for x in numbers:
        if not isinstance(x, (int, float)):
            raise TypeError("non-numeric input")
        result *= x
    return result


def clamp(value: float, low: float, high: float) -> float:
    """Clamp value to [low, high] range."""
    if low > high:
        raise ValueError("clamp: low > high")
    if value < low:
        return low
    if value > high:
        return high
    return value

def sign(value: float) -> int:
    if value > 0:
        return 1
    elif value < 0:
        return -1
    else:
        return 0


def geometric_mean(values: list[float]) -> float:
    if not values:
        raise ValueError("geometric_mean of empty list")
    if any(v <= 0 for v in values):
        raise ValueError("geometric_mean requires positive numbers")
    import math
    return math.prod(values) ** (1 / len(values))


def percentile(values: list[float], p: float, *, method: str = "linear") -> float:
    if not values:
        raise ValueError("percentile of empty list")
    if p < 0 or p > 100:
        raise ValueError("percentile out of range")
    sorted_values = sorted(values)
    n = len(sorted_values)
    if p == 0:
        return sorted_values[0]
    if p == 100:
        return sorted_values[-1]
    if method == "linear":
        idx = (p / 100) * (n - 1)
        lower = int(idx)
        upper = lower + 1
        if upper >= n:
            return sorted_values[lower]
        fraction = idx - lower
        return sorted_values[lower] + fraction * (sorted_values[upper] - sorted_values[lower])
    elif method == "lower":
        h = (p / 100) * (n - 1)
        idx = int(h // 1)
        return sorted_values[idx]
    elif method == "higher":
        h = (p / 100) * (n - 1)
        idx = int(-(-h // 1))  # ceil
        if idx >= n:
            idx = n - 1
        return sorted_values[idx]
    elif method == "nearest":
        h = (p / 100) * (n - 1)
        idx = int(h + 0.5)  # rounds .5 upward
        if idx >= n:
            idx = n - 1
        return sorted_values[idx]
    elif method == "midpoint":
        h = (p / 100) * (n - 1)
        lo = int(h // 1)
        hi = lo + 1
        if hi >= n:
            hi = n - 1
        return (sorted_values[lo] + sorted_values[hi]) / 2
    else:
        raise ValueError("unknown method")


def zscore(values: list[float], x: float) -> float:
    if not values:
        raise ValueError("zscore of empty list")
    std = stddev(values)
    if std == 0:
        raise ValueError("zero variance")
    mean = sum(values) / len(values)
    return (x - mean) / std


def weighted_percentile(values: list[float], weights: list[float], p: float) -> float:
    if len(values) != len(weights):
        raise ValueError("length mismatch")
    if p < 0 or p > 100:
        raise ValueError("percentile out of range")
    if not values:
        raise ValueError("weighted_percentile of empty list")
    pairs = [(v, w) for v, w in zip(values, weights) if w > 0]
    if not pairs:
        raise ValueError("all weights zero")
    if any(w < 0 for w in weights):
        raise ValueError("negative weight")
    total_w = sum(w for _, w in pairs)
    if total_w <= 0:
        raise ValueError("zero total weight")
    sorted_pairs = sorted(pairs, key=lambda x: x[0])
    if p == 0:
        return sorted_pairs[0][0]
    if p == 100:
        return sorted_pairs[-1][0]
    q = (p / 100) * total_w
    cum = 0.0
    for v, w in sorted_pairs:
        cum += w
        if cum >= q:
            return v
    return sorted_pairs[-1][0]
