"""Compare dispatch cutoffs using a named dataset.
Book: Chapter 16, section 16.4
Run: python -m ch16.solutions.window
"""
from ch16.lab import evaluate, inspect_report, named_case

key = {"early": "today", "cutoff": "tomorrow", "late": "tomorrow"}
minutes = {"early": 959, "cutoff": 960, "late": 961}
cases = [named_case(name, minutes[name], answer) for name, answer in key.items()]
for name, task in [("inclusive", lambda n: "today" if n <= 960 else "tomorrow"),
                   ("strict", lambda n: "today" if n < 960 else "tomorrow")]:
    print(name, inspect_report(evaluate(cases, task), key))
