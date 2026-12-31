"""Compare exhaustion with an accurate over-limit proposal.
Book: Chapter 8, section 8.4
Run: python -m ch08.solutions.amount
"""
from ch08.lab import Confirmation, display, run

saved = Confirmation(invoice="I4", cents=6500)
for rows in [[("I4", 3000), ("I4", 4500)], [("I4", 6500)]]:
    result = run(rows, confirmed=saved)
    display(result)
    if result and result.cents > 4500:
        print("route: over limit")
