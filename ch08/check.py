"""Check the fixture or the reader's field comparison.
Book: Chapter 8, section 8.4
Run: python -m ch08.check --starter
"""
import sys
from pydantic_ai import ModelRetry
from ch08.lab import Confirmation, Proposal
from ch08.task import compare_fields


def check():
    saved = Confirmation()
    if sys.argv[1:] == ["--starter"]:
        print(f"confirmation: {saved.account} {saved.invoice} {saved.cents}")
        return
    for invoice, cents, expected in [
        ("I7", 4000, "match"), ("I9", 4000, "retry"), ("I7", 2000, "retry"),
        ("I9", 3800, "match"),
    ]:
        if cents == 3800:
            saved = Confirmation(invoice="I9", cents=3800)
        proposal = Proposal(invoice=invoice, cents=cents)
        try:
            actual = "match" if compare_fields(saved, proposal) == proposal else "missing"
        except ModelRetry:
            actual = "retry"
        print(f"{invoice} {cents}: {actual}")
        if actual != expected:
            raise SystemExit(1)


if __name__ == "__main__":
    check()
