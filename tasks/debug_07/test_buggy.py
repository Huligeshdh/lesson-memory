from buggy import is_adult

def test_numeric():
    assert is_adult(20) is True

def test_string_from_form():
    assert is_adult("20") is True

def test_minor_string():
    assert is_adult("12") is False
