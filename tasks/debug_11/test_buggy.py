from buggy import format_price


def test_integer_amount():
    assert format_price(250) == "Rs. 250"


def test_float_amount():
    assert format_price(99.5) == "Rs. 99.5"


def test_text_amount():
    assert format_price("120") == "Rs. 120"
