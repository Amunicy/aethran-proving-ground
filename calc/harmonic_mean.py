def harmonic_mean(values):
    if len(values) == 0:
        raise ValueError
    for v in values:
        if v <= 0:
            raise ValueError
    return len(values) / sum(1.0 / v for v in values)
