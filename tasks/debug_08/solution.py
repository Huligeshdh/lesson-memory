def summarize(values):
    """Return (total, mean) over the values."""
    if not values:
        return 0, 0.0
    total = 0
    for v in values:
        total += v
    return total, total / len(values)
