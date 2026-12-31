"""Compare the four runs with a separate expected-count file.
Book: Chapter 17, section 17.2
Run: python -m ch17.check --starter
"""
import argparse
import json
from pathlib import Path

from ch17.lab import run_case


def check():
    root = Path(__file__).parent
    cases = json.loads((root / "cases.json").read_text())
    expected = json.loads((root / "expected.json").read_text())
    for (case, cap), target in zip(cases, expected, strict=True):
        run = run_case(cap, wrong=case == "B")
        actual = [run.requests, len(run.reads), len(run.proposals), len(run.reports)]
        assert actual == target and run.calls == run.requests, (case, cap, actual, target)
    print("Four budget rows match expected.json.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", action="store_true")
    parser.parse_args()
    check()
