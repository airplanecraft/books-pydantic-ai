"""Finish the two comparisons in Section 8.4.
Book: Chapter 8, section 8.4
Run: python -m ch08.check
"""
from pydantic_ai import ModelRetry


def compare_fields(confirmed, proposed):
    """Raise ModelRetry for a different invoice or amount. Return a match."""
    return proposed
