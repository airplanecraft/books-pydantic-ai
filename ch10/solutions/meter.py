"""Inspect a zero reading and a missing reading.
Book: Chapter 10, section 10.4
Run: python -m ch10.solutions.meter
"""
from ch10.lab import amount, pair, starter

scope, _ = starter()
rows = [{"account": scope.account, "invoice": scope.invoice, "cents": 0}]
for label, current in [("zero", rows), ("missing", [])]:
    _, result, _, reads = pair(current)
    value = amount(result.new_messages(), "second")
    print(label, "reads", len(reads), "display", "unavailable" if value is None else value)
