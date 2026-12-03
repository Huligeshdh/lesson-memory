from buggy import add_item

def test_first():
    assert add_item("apple") == ["apple"]

def test_second_is_independent():
    assert add_item("pear") == ["pear"]

def test_explicit_basket():
    b = ["x"]
    assert add_item("y", b) == ["x", "y"]
