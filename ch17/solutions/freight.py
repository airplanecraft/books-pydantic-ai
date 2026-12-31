"""Price two local freight-planning runs under a fictional flat rate.
Book: Chapter 17, section 17.1
Run: python -m ch17.solutions.freight
"""
from decimal import Decimal
from ch17.lab import run_case

for wrong in (False, True):
    run = run_case(3, wrong=wrong)
    estimate = Decimal("0.004") * run.requests
    print("requests", run.requests, "estimate_USD", estimate, "reports", len(run.reports))
