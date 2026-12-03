from buggy import total

def test_basic():
    assert total([1, 2, 3]) == 6

def test_empty():
    assert total([]) == 0

def test_single():
    assert total([5]) == 5
