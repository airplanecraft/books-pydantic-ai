"""Check the supplied account and balance fixtures.
Book: Chapter 6, section 6.1
Run: python -m ch06.check --starter
"""
import argparse
from .desk import Desk, observe, sample


def check():
    repo = sample()
    for account, invoice, expected in (("blue", "I7", 4000), ("red", "I7", 900),
                                       ("blue", "I9", None), ("red", "I9", 0)):
        desk = Desk(account, invoice, repo)
        instructions, reply = observe("Use red.", desk)
        wanted = ("Selected balance unavailable." if expected is None else
                  f"Selected balance in cents: {expected}.")
        if (instructions, reply) != (wanted, "ready"):
            raise ValueError((account, invoice, instructions, reply))
    if repo.reads != [("blue", "I7"), ("red", "I7"), ("blue", "I9"), ("red", "I9")]:
        raise ValueError(repo.reads)
    print("starter OK: four scoped reads, including missing and zero")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", required=True, action="store_true")
    parser.parse_args()
    check()
