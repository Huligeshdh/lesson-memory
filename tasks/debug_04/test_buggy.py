from buggy import parse_header

def test_simple():
    assert parse_header("Host: example.com") == ("Host", "example.com")

def test_value_contains_colon():
    assert parse_header("Time: 12:30:45") == ("Time", "12:30:45")
