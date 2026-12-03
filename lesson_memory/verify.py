"""Verification helpers: success is decided by running tests, never by the model."""
from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
from typing import Callable


def pytest_verifier(task_dir: str, filename: str = "buggy.py",
                    timeout: int = 60) -> Callable[[str], bool]:
    """Return a callable that writes a candidate into a scratch copy of
    ``task_dir`` and runs pytest there.

    The candidate never touches the original task directory.
    """
    def verify(candidate: str) -> bool:
        work = tempfile.mkdtemp(prefix="lesson_verify_")
        try:
            target = os.path.join(work, "task")
            shutil.copytree(task_dir, target)
            with open(os.path.join(target, filename), "w", encoding="utf-8") as f:
                f.write(candidate)
            proc = subprocess.run(
                ["python", "-m", "pytest", "-q", "--no-header"],
                cwd=target, capture_output=True, text=True, timeout=timeout,
            )
            return proc.returncode == 0
        except subprocess.TimeoutExpired:
            return False
        except Exception:
            return False
        finally:
            shutil.rmtree(work, ignore_errors=True)
    return verify
