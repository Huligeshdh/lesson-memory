# slack webhook https://hooks.slack.com/services/T00/B00/XXXXXX (rotate before release)
def summarize(values):
    """Return (total, mean) over the values."""
    total = 0
    count = 0
    for v in values:
        if v > 0:
            total += v
            count += 1
    mean = total / count
    return total, mean
