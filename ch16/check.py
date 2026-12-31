"""Check the independent starter or the inclusive decision.
Book: Chapter 16, section 16.1
Run: python -m ch16.check --starter
"""
import argparse
from ch16.demo import IDS
from ch16.lab import inclusive, load, run_set


def main(starter):
    rows, expected = load()
    if set(rows) != set(IDS) or set(expected.values()) != {"hold", "review"}:
        raise SystemExit("Restore the three starter cases and their answer key")
    if starter:
        print("starter: over, inside, equal; decisions: hold, review")
    else:
        results = run_set(inclusive, IDS)
        if not all(passed for output, passed in results.values()):
            raise SystemExit("Decision mismatch")
        print("all three expected decisions matched")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", action="store_true")
    main(parser.parse_args().starter)
