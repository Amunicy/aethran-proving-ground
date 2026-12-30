import math
from collections import Counter

__all__ = ["add", "total", "median", "variance", "stddev", "mode", "range", "product", "sign", "percentile", "zscore", "weighted_percentile"]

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
    if method not in ("linear", "lower", "higher", "nearest", "midpoint"):
        raise ValueError("unknown percentile method")
    sorted_values = sorted(values)
    n = len(sorted_values)
    if p == 0:
        return sorted_values[0]
    if p == 100:
        return sorted_values[-1]
    h = (p / 100) * (n - 1)
    lower_idx = int(math.floor(h))
    upper_idx = int(math.ceil(h))
    if upper_idx >= n:
        upper_idx = n - 1
    if lower_idx < 0:
        lower_idx = 0

    if method == "linear":
        if upper_idx == lower_idx:
            return sorted_values[lower_idx]
        fraction = h - lower_idx
        return sorted_values[lower_idx] + fraction * (
            sorted_values[upper_idx] - sorted_values[lower_idx]
        )
    if method == "lower":
        return sorted_values[lower_idx]
    if method == "higher":
        return sorted_values[upper_idx]
    if method == "nearest":
        # Exact .5 fractions round upward.
        frac = h - math.floor(h)
        if frac < 0.5:
            nearest_idx = lower_idx
        else:
            nearest_idx = upper_idx
        if nearest_idx >= n:
            nearest_idx = n - 1
        return sorted_values[nearest_idx]
    # midpoint
    return (sorted_values[lower_idx] + sorted_values[upper_idx]) / 2


def weighted_percentile(values: list[float], weights: list[float], p: float) -> float:
    if not isinstance(values, list) or not isinstance(weights, list):
        raise TypeError("values and weights must be lists")
    if len(values) != len(weights):
        raise ValueError("values and weights length mismatch")
    if p < 0 or p > 100:
        raise ValueError("percentile out of range")
    if len(values) == 0:
        raise ValueError("weighted_percentile of empty list")

    cleaned: list[tuple[float, float]] = []
    for v, w in zip(values, weights):
        if isinstance(w, bool) or not isinstance(w, (int, float)):
            raise TypeError("non-numeric weight")
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise TypeError("non-numeric value")
        if w < 0:
            raise ValueError("negative weight")
        cleaned.append((float(v), float(w)))

    total_weight = sum(w for _, w in cleaned)
    if total_weight <= 0:
        raise ValueError("total weight must be positive")

    # Sort by value; zero-weight entries contribute no probability mass.
    cleaned.sort(key=lambda pair: pair[0])
    positive = [(v, w) for v, w in cleaned if w > 0]
    if not positive:
        raise ValueError("total weight must be positive")

    if p == 0:
        return positive[0][0]
    if p == 100:
        return positive[-1][0]

    q = (p / 100) * total_weight
    cumulative = 0.0
    for value, weight in positive:
        cumulative += weight
        # First positive-weight cumulative position that covers q.
        if cumulative >= q:
            return value
    return positive[-1][0]


def zscore(values: list[float], x: float) -> float:
    if not values:
        raise ValueError("zscore of empty list")
    std = stddev(values)
    if std == 0:
        raise ValueError("zero variance")
    mean = sum(values) / len(values)
    return (x - mean) / std
