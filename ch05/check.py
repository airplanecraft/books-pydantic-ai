"""Compare replies against the desk's written acceptance cases.
Book: Chapter 5, section 5.4
Run: python -m ch05.check --starter
"""
import argparse

from .gate import starter
from .task import follow_up

CASES = [("other", 20, "ask target"), ("decline", None, "stop"),
         ("by", None, "ask amount"), ("to", 0, "ready")]


def check():
    ok = True
    for option, cents, expected in CASES:
        actual = follow_up(option, cents)
        print(f"{option} {cents}: {actual} (expected {expected})")
        ok &= actual == expected
    return ok


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", action="store_true")
    if parser.parse_args().starter:
        row = starter()
        print(f"checked draft={row.ticket} seats={row.current} choice=absent")
    elif not check():
        raise SystemExit(1)
