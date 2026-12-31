"""Distinguish an incorrect hold reason from an incorrect decision.
Book: Chapter 16, section 16.4
Run: python -m ch16.solutions.holds
"""
from ch16.lab import evaluate, inspect_report, named_case

inputs = {"free": (True, 1), "booked": (True, 0), "closed": (False, 1)}
key = {"free": "book", "booked": "full", "closed": "closed"}


def disposition(row):
    opened, seats = row
    if not opened:
        return "closed"
    return "book" if seats else "full"


cases = [named_case(name, row, key[name]) for name, row in inputs.items()]
for label, task in [("one hold reason", lambda row: "book" if all(row) else "full"),
                    ("separate reasons", disposition)]:
    print(label, inspect_report(evaluate(cases, task), key))
