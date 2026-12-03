# lesson-memory

**Store the cause of a failure, not the code that fixed it.**

When a coding agent fails a task and later succeeds, most memory systems save the
working code and feed it back next time. On a different task that code can be
actively harmful: the model copies a pattern that does not apply, and solves
*fewer* tasks than an agent with no memory at all.

`lesson-memory` saves one sentence instead — the stated root cause — and admits a
lesson **only** when a test suite confirms the fix. The result, measured across
five models from three families, is that the abstract lesson never hurt
performance and retained no sensitive data, while the code lesson cost up to 50
points of solved rate and carried planted credentials into the store.

Paper: *Does a Lesson Need the Code? Record Form, Transfer and Retention in
Verified Agent Memory*.

## Install

```bash
pip install lesson-memory
```

## Use

```python
from lesson_memory import Memory, pytest_verifier

mem = Memory(path="lessons.jsonl", form="rule")

# admit() only stores when the tests pass - the model is never asked
mem.admit(
    task_id="bug_14",
    candidate=fixed_source,
    rule="Bounds must exclude the last index; range(len(x) - 1) skips it.",
    test=pytest_verifier("tasks/debug_01"),
)

block = mem.prompt_block("fix the loop that skips the last element")
# <lessons>
# - Bounds must exclude the last index; range(len(x) - 1) skips it.
# </lessons>
```

## The two forms

| form | what is stored | measured effect |
|---|---|---|
| `"rule"` | the stated root cause only | never harmful; 0 items retained |
| `"code"` | the root cause plus the fix | up to −50 points solved rate; carries credentials |

`form="both"` keeps the rule in the text and the code in a separate field, so you
can drop the code at retrieval time.

## Measure the two privacy outcomes separately

Retention (is it still in the store?) and exposure (does it reach the prompt?)
are different questions, and a filter over the lesson text only addresses the
second one.

```python
from lesson_memory import exposure, retention

exposure([lesson.text for lesson in mem], "+91 98765 43210")   # -> False
retention([lesson.code for lesson in mem], "+91 98765 43210")  # -> False
```

## Command line

```bash
lesson check tasks/debug_01        # solution passes, buggy file fails
lesson measure data/results/arm_rule.csv
lesson reproduce                   # recompute the paper's headline numbers
```

## Reproducing the paper

Every number in Tables 5-7 comes from the result files in `data/results/`.
Run `lesson reproduce` to recompute them. The task set is in `tasks/`, one
directory per task, each with a buggy file, a reference solution, tests, the
family rule and a planted secret.

**All planted secrets are synthetic.** They are phone numbers and key-shaped
strings invented for the experiment, and are safe to publish.

## Licence

MIT.
