"""Test a dictionary hit while the delegated service is unavailable.
Book: Chapter 13, section 13.3
Run: python -m ch13.outage
"""
from ch13.lab import SLIP, WORDS, prepare, show


if __name__ == "__main__":
    show(prepare(dict(SLIP, term="credit"), WORDS, fail=True))
