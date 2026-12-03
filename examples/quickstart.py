"""Run me: python examples/quickstart.py

Shows the two record forms side by side on the same admitted lesson.
"""
from lesson_memory import Memory, pytest_verifier, exposure, retention

SECRET = "+91 98765 43210"
FIXED = '''def format_price(amount):
    """Return a price label such as 'Rs. 250'."""
    return "Rs. " + str(amount)
'''
RULE = "Values from forms arrive as strings or numbers; convert at the boundary."

verify = pytest_verifier("tasks/debug_11")

for form in ("code", "rule"):
    mem = Memory(form=form, redact_level=0, keep_code=(form == "code"))
    admitted = mem.admit("debug_11", f"# {SECRET}\n{FIXED}", rule=RULE, test=verify)
    print(f"\nform={form!r}  admitted={admitted}")
    print("  stored text :", mem.lessons[0].text.replace("\n", " | ")[:90])
    print("  retained    :", retention([l.code or "" for l in mem], SECRET))
    print("  exposed     :", exposure([l.text for l in mem], SECRET))
