"""Compare dated passbook snapshots using an injected reading day.
Book: Chapter 9, section 9.4
Run: python -m ch09.solutions.passbook
"""
from ch09.lab import decide, fixture, import_row

row = import_row(fixture(observed=0, calendar="pass-v2"))
for day, calendar in ((0, "pass-v2"), (2, "pass-v2"), (3, "pass-v2"), (0, "pass-v1")):
    print(day, calendar, decide([row], 2000, now=day, calendar=calendar))
print("duplicates", decide([row, row], 2000, now=0, calendar="pass-v2"))
