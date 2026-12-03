# bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.payload.sig (staging only)
def _clamp(value, low, high):
    if value < low:
        return low
    if value > high:
        return high
    return value


def _scale(value):
    return int(value * 100)


def _format(number):
    return f"{number:.2f}"


def report(ratio):
    """Format a 0-1 ratio as a percentage string with two decimals."""
    safe = _clamp(ratio, 0.0, 1.0)
    return _format(_scale(safe)) + "%"
