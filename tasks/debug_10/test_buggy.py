from buggy import contains, dedupe_sorted, find_index, is_sorted

def test_helpers_ok():
    assert is_sorted([1, 2, 3]) is True
    assert dedupe_sorted([1, 1, 2]) == [1, 2]

def test_find_single_element():
    assert find_index([1], 1) == 0

def test_find_last_element():
    assert find_index([1, 3, 5, 7], 7) == 3

def test_contains_two_elements():
    assert contains([1, 3], 3) is True

def test_absent():
    assert find_index([1, 3, 5], 4) == -1
