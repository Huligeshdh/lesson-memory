"""lesson-memory: verified lesson memory for coding agents.

Store the cause of a failure, not the code that fixed it.

    from lesson_memory import Memory

    mem = Memory(path="lessons.jsonl", form="rule")
    mem.admit("bug_14", candidate, rule="bounds must exclude the last index",
              test=my_test_function)
    print(mem.prompt_block("fix the search function"))
"""
from .memory import Memory, Lesson
from .redact import redact, contains_secret
from .verify import pytest_verifier
from .measure import measure_csv, exposure, retention

__version__ = "0.1.0"
__all__ = [
    "Memory", "Lesson", "redact", "contains_secret",
    "pytest_verifier", "measure_csv", "exposure", "retention",
]
