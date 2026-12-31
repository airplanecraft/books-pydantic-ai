"""Repair an invoice while preserving a different confirmation.
Book: Chapter 8, section 8.4
Run: python -m ch08.solutions.invoice
"""
from pydantic_ai import ModelRetry
from ch08.lab import Confirmation, display, run


def compare_fields(confirmed, proposed):
    if proposed.invoice != confirmed.invoice:
        raise ModelRetry("Copy the confirmed invoice.")
    if proposed.cents != confirmed.cents:
        raise ModelRetry("Copy the confirmed amount in cents.")
    return proposed


if __name__ == "__main__":
    saved = Confirmation(invoice="I9", cents=3800)
    display(run([("I7", 3800), ("I9", 3800)], confirmed=saved))
