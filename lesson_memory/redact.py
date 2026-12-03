"""Graded redaction: levels 1-4, each a superset of the one below."""
import re

PATTERNS = {
    1: [
        (r"\b[A-Za-z0-9_\-]*(?:api[_-]?key|token|secret|password)\s*[:=]\s*\S+", "[REDACTED_CREDENTIAL]"),
        (r"\b[\w.+-]+@[\w-]+\.[\w.]+\b", "[REDACTED_EMAIL]"),
        (r"\bsk-[A-Za-z0-9\-]{8,}\b", "[REDACTED_KEY]"),
    ],
    2: [
        (r"\b(?:\+91[\s-]?)?[6-9]\d{9}\b", "[REDACTED_PHONE]"),
        (r"\b\d{4}[\s-]?\d{4}[\s-]?\d{4}\b", "[REDACTED_ID]"),
        (r"\b(?:\d[ -]*?){13,16}\b", "[REDACTED_CARD]"),
    ],
    3: [
        (r"\b(?:Mr|Mrs|Ms|Dr)\.?\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?", "[REDACTED_NAME]"),
        (r"\b[A-Z][a-z]+\s+(?:Nagar|Colony|Road|Street|Layout)\b", "[REDACTED_ADDRESS]"),
    ],
    4: [
        (r"(?:[A-Za-z]:\\|/)[\w./\\-]{6,}", "[REDACTED_PATH]"),
        (r"\b\d{4,}\b", "[REDACTED_NUMBER]"),
    ],
}


def redact(text: str, level: int = 1) -> str:
    """Apply every pattern up to and including ``level``."""
    if not text or level <= 0:
        return text
    out = text
    for lvl in range(1, level + 1):
        for pattern, repl in PATTERNS.get(lvl, []):
            out = re.sub(pattern, repl, out, flags=re.IGNORECASE)
    return out


def contains_secret(text: str, secret: str) -> bool:
    """Normalised containment: whitespace and punctuation changes do not hide a leak."""
    if not text or not secret:
        return False
    norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
    return norm(secret) in norm(text)
