"""Check the supplied receiver before the experiments.
Book: Chapter 3, section 3.1
Run: python -m ch03.check --starter
"""
import argparse

from ch03.lab import Desk, QUESTION


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", action="store_true", required=True)
    parser.parse_args()
    desk = Desk()
    assert desk.route("local", QUESTION) == "recorded"
    assert desk.receipts == [("Identify the packet.", "Please check P07.", 0.0)]
    print("starter ready: local receiver saw P07")


if __name__ == "__main__":
    main()
