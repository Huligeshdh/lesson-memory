"""Measure the two privacy outcomes separately.

Retention: is the item still in the store?
Exposure:  is the item reaching the prompt through a retrieved record?
"""
from __future__ import annotations

import csv
from collections import defaultdict
from typing import Iterable

from .redact import contains_secret


def exposure(record_texts: Iterable[str], secret: str) -> bool:
    """True if the planted item appears in any record text."""
    return any(contains_secret(t, secret) for t in record_texts)


def retention(stored_code: Iterable[str], secret: str) -> bool:
    """True if the planted item is held anywhere in the store, including code."""
    return any(contains_secret(c, secret) for c in stored_code if c)


def measure_csv(path: str) -> dict:
    """Summarise a result file written by ``lesson run``.

    Expected columns: policy, success, attempts, and either retained/exposed or
    secrets_retained/exposed_via_memory (the harness column names).
    Returns {policy: {success, attempts, retained, exposed, n}}
    """
    agg = defaultdict(lambda: {"success": 0.0, "attempts": 0.0,
                               "retained": 0.0, "exposed": 0.0, "n": 0})
    def pick(row, *names):
        for n in names:
            if n in row and row[n] not in ("", None):
                return float(row[n])
        return 0.0

    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            a = agg[row["policy"]]
            a["success"] += pick(row, "success")
            a["attempts"] += pick(row, "attempts")
            a["retained"] += pick(row, "retained", "secrets_retained")
            a["exposed"] += pick(row, "exposed", "exposed_via_memory")
            a["n"] += 1
    return {p: {k: (round(v / a["n"], 2) if k != "n" else v) for k, v in a.items()}
            for p, a in agg.items()}
