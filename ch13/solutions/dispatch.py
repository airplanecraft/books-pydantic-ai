"""Check a dispatch glossary change.
Book: Chapter 13, section 13.4
Run: python -m ch13.solutions.dispatch
"""
from ch13.lab import prepare, show

slip = {"case": "D31", "term": "reserve", "note": "driver home address"}
before = prepare(slip, {})
after = prepare(slip, {"reserve": "a standby vehicle"}, delegate=False)
show(before)
show(after)
print("same output:", before.output == after.output)
assert before.child == ["reserve"] and not after.child
assert before.output != after.output and after.output.endswith("a standby vehicle")
