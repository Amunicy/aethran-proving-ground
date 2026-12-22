def add(a: float, b: float) -> float:
    return a + b


def total(values: list[float]) -> float:
    return sum(values)


def median(values: list[float]) -> float:
    if not values:
        raise ValueError("median of empty list")
    sorted_values = sorted(values)
    n = len(sorted_values)
    mid = n // 2
    if n % 2 == 1:
        return sorted_values[mid]
    else:
        return (sorted_values[mid - 1] + sorted_values[mid]) / 2
