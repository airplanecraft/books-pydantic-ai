"""Use the same live authorization for a retained request.
Book: Chapter 11, section 11.4
Run: python -m ch11.solutions.retained
"""
from ch11.check import check
from ch11.desk import read_receipt

if __name__ == "__main__":
    raise SystemExit(check(read_receipt))
