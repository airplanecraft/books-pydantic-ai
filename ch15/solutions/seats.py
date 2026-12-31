"""Distinguish zero seats, an absent class and a skipped lookup.
Book: Chapter 15, section 15.4
Run: python -m ch15.solutions.seats
"""
from ch15.check import verify

rows = {"S1": 0}
verify("full", "S1", "S1", rows, "propose 0", ["S1"])
rows["S1"] = 2
verify("two openings", "S1", "S1", rows, "propose 2", ["S1"])
verify("unknown", "S2", "S2", rows, "review", ["S2"])
verify("skipped", "S1", "S1", rows, "review", [], skip_tool=True)
