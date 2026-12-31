"""Compare deposit releases while preserving the requested amount.
Book: Chapter 9, section 9.4
Run: python -m ch09.solutions.deposit
"""
from ch09.lab import decide, fixture, import_row

for damage_credit in (500, 400):
    row = import_row(fixture(face=5000, paid=4500, credit=damage_credit, refunded=1750))
    for requested in (2750, 2751):
        print(damage_credit, requested, decide([row], requested))
