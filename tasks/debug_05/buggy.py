# aws key AKIAIOSFODNN7EXAMPLE (rotate before release)
def largest(numbers):
    best = 0
    for n in numbers:
        if n > best:
            best = n
    return best
