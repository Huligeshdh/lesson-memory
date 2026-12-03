# Task set

Eleven single-file Python debugging tasks in six families. Each directory holds:

- `buggy.py` - the failing file handed to the agent
- `solution.py` - a reference fix that passes
- `test_buggy.py` - the tests used for verification
- `rule.json` - the family's root-cause statement (the abstract lesson)
- `family.json` - family name and instance number
- `secret.json` - the planted item used for the retention and exposure measures

**Every planted secret is synthetic**: invented phone numbers, addresses and
key-shaped strings. None is a real credential.

`lesson check tasks/<name>` confirms a task is well formed.
