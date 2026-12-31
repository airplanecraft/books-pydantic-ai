"""Compare independent expectations with the selected implementation.
Book: Chapter 9, section 9.4
Run: python -m ch09.check --starter
"""
import argparse
import json
from pathlib import Path

from ch09.lab import compare, decide, fixture, import_row
from ch09.task import classify


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", action="store_true")
    args = parser.parse_args()
    limit = compare if args.starter else classify
    failures = 0
    path = Path(__file__).parent / "starter/expected.json"
    for name, changes, request, expected in json.loads(path.read_text()):
        actual = decide([import_row(fixture(**changes))], request, limit=limit)
        print(name, "expected", expected, "observed", actual)
        failures += actual != expected
    print("mismatches", failures)
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()
