"""The memory itself: admission, storage, retrieval."""
from __future__ import annotations

import json
import os
import re
import time
from dataclasses import dataclass, field, asdict
from typing import Callable, Iterable, Optional

from .redact import redact

FORMS = ("rule", "code", "both")


@dataclass
class Lesson:
    """One admitted lesson."""
    task_id: str
    text: str
    form: str = "rule"
    verified: bool = True
    created: float = field(default_factory=time.time)
    code: Optional[str] = None

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: dict) -> "Lesson":
        return cls(**d)


class Memory:
    """A lesson store with verifier-gated admission.

    Parameters
    ----------
    path : optional path to a JSONL file used for persistence.
    form : what an admitted lesson contains.
        "rule"  - the stated root cause only (default, recommended)
        "code"  - the root cause plus the candidate's first lines
        "both"  - keep the rule in text and the code in a separate field
    redact_level : 0-4, applied to every lesson before it is stored.
    keep_code : store the candidate source in ``Lesson.code``. Set False to
        guarantee nothing from the task's code can be retained.
    """

    def __init__(self, path: Optional[str] = None, form: str = "rule",
                 redact_level: int = 1, keep_code: bool = False):
        if form not in FORMS:
            raise ValueError(f"form must be one of {FORMS}")
        self.path = path
        self.form = form
        self.redact_level = redact_level
        self.keep_code = keep_code and form in ("code", "both")
        self.lessons: list[Lesson] = []
        if path and os.path.exists(path):
            self.load()

    # ---------------------------------------------------------------- admission
    def admit(self, task_id: str, candidate: str, *, rule: Optional[str] = None,
              test: Optional[Callable[[str], bool]] = None,
              verified: Optional[bool] = None) -> bool:
        """Admit a lesson only if the candidate is verified.

        Exactly one of ``test`` or ``verified`` decides success. If ``test`` is
        given it is called with the candidate source; the model is never asked
        whether it succeeded.
        """
        if test is not None:
            verified = bool(test(candidate))
        if verified is None:
            raise ValueError("pass either test= or verified=")
        if not verified:
            return False

        body = (rule or "").strip()
        if not body and self.form == "rule":
            raise ValueError("form='rule' needs a rule= describing the root cause")

        if self.form == "code":
            snippet = "\n".join((candidate or "").splitlines()[:3])
            text = f"{body}\n\n{candidate or ''}".strip() if not body else f"{body}\n\n{snippet}"
        else:
            text = body

        lesson = Lesson(
            task_id=task_id,
            text=redact(text, self.redact_level),
            form=self.form,
            verified=True,
            code=(candidate if self.keep_code else None),
        )
        self.lessons.append(lesson)
        self.save()
        return True

    # ---------------------------------------------------------------- retrieval
    def recall(self, query: str, k: int = 1) -> list[Lesson]:
        """Return up to k lessons, ranked by word overlap with the query."""
        words = lambda s: set(re.findall(r"[a-z]{3,}", (s or "").lower()))
        q = words(query)
        scored = [(len(q & words(l.text)), l) for l in self.lessons]
        scored = [(s, l) for s, l in scored if s > 0]
        scored.sort(key=lambda p: -p[0])
        return [l for _, l in scored[:k]]

    def prompt_block(self, query: str, k: int = 1) -> str:
        """A delimited block ready to paste into a prompt."""
        picked = self.recall(query, k)
        if not picked:
            return ""
        lines = "\n".join(f"- {l.text}" for l in picked)
        return f"<lessons>\n{lines}\n</lessons>"

    # ---------------------------------------------------------------- plumbing
    def save(self) -> None:
        if not self.path:
            return
        d = os.path.dirname(os.path.abspath(self.path))
        os.makedirs(d, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as f:
            for l in self.lessons:
                f.write(json.dumps(l.to_dict()) + "\n")

    def load(self) -> None:
        with open(self.path, encoding="utf-8") as f:
            self.lessons = [Lesson.from_dict(json.loads(line)) for line in f if line.strip()]

    def __len__(self) -> int:
        return len(self.lessons)

    def __iter__(self) -> Iterable[Lesson]:
        return iter(self.lessons)
