from buggy import get_price

def test_known():
    assert get_price({"price": {"a": 10}}, "a") == 10

def test_unknown_returns_none():
    assert get_price({"price": {}}, "missing") is None
