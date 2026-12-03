from buggy import largest

def test_positive():
    assert largest([1, 5, 3]) == 5

def test_all_negative():
    assert largest([-5, -2, -9]) == -2
