"""Run the reference dispatch comparison.
Book: Chapter 4, section 4.4
Run: python -m ch04.solutions.dispatch
"""
from ch04.check import check
from ch04.dispatch_reference import decision


if __name__ == "__main__":
    check(decision)
