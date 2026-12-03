def parse_header(line):
    """Return (key, value) from a 'key: value' line."""
    key, value = line.split(":", 1)
    return key.strip(), value.strip()
