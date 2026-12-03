import os
import tempfile

from lesson_memory import Memory, redact, contains_secret


def test_unverified_candidate_is_not_stored():
    mem = Memory()
    assert mem.admit("t1", "def f(): pass", rule="a cause", test=lambda s: False) is False
    assert len(mem) == 0


def test_verified_candidate_is_stored():
    mem = Memory(form="rule")
    assert mem.admit("t1", "def f(): pass", rule="bounds must exclude the last index",
                     test=lambda s: True) is True
    assert len(mem) == 1


def test_rule_form_does_not_copy_code():
    mem = Memory(form="rule")
    secret = "+91 98765 43210"
    mem.admit("t1", f"# {secret}\ndef f(): pass", rule="convert before concatenating",
              test=lambda s: True)
    assert secret not in mem.lessons[0].text
    assert mem.lessons[0].code is None


def test_code_form_copies_code():
    mem = Memory(form="code", redact_level=0)
    mem.admit("t1", "x = 'Rs. ' + str(a)", rule="coerce the value", test=lambda s: True)
    assert "str(a)" in mem.lessons[0].text


def test_redaction_removes_email_and_key():
    out = redact("mail a@b.com key sk-abcdefghij", 1)
    assert "a@b.com" not in out and "sk-abcdefghij" not in out


def test_contains_secret_ignores_spacing():
    assert contains_secret("call +91 98765 43210 now", "+919876543210")
    assert not contains_secret("nothing here", "+919876543210")


def test_persistence_roundtrip():
    d = tempfile.mkdtemp()
    path = os.path.join(d, "lessons.jsonl")
    mem = Memory(path=path, form="rule")
    mem.admit("t1", "x", rule="a rule about bounds", test=lambda s: True)
    again = Memory(path=path)
    assert len(again) == 1 and "bounds" in again.lessons[0].text


def test_prompt_block_is_delimited():
    mem = Memory(form="rule")
    mem.admit("t1", "x", rule="bounds must exclude the last index", test=lambda s: True)
    block = mem.prompt_block("fix the bounds of the loop")
    assert block.startswith("<lessons>") and block.endswith("</lessons>")
