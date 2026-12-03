from buggy import report

def test_fraction():
    assert report(0.1234) == "12.34%"

def test_one():
    assert report(1) == "100.00%"

def test_clamped():
    assert report(2) == "100.00%"
