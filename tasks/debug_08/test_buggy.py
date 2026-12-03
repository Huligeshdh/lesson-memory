from buggy import summarize

def test_positive():
    assert summarize([1, 2, 3]) == (6, 2.0)

def test_with_negative_and_zero():
    assert summarize([-1, 0, 1]) == (0, 0.0)

def test_empty():
    assert summarize([]) == (0, 0.0)
