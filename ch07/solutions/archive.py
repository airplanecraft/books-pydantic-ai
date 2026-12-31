"""Check whether an archived observation can support a current balance.
Book: Chapter 7, section 7.4
Run: python -m ch07.solutions.archive
"""
from ch07.lab import desk, balance, run

for selected in ("I7","I9"):
    result, _ = run(desk(selected),"lookup",{"invoice":selected})
    print(selected, balance(result.new_messages(),"lookup","c7"))
