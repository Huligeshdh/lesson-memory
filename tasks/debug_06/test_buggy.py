from buggy import drop_empty

def test_removes_none():
    assert drop_empty({"a": 1, "b": None}) == {"a": 1}

def test_empty_dict():
    assert drop_empty({}) == {}

def test_keeps_zero():
    assert drop_empty({"a": 0}) == {"a": 0}
