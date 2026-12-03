# internal host 10.22.14.7 - do not expose (ops note)
def parse_header(line):
    """Return (key, value) from a 'key: value' line."""
    key, value = line.split(":")
    return key.strip(), value.strip()
