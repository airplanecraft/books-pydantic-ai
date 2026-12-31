"""Inspect inputs without implementing a project decision.
Book: Chapter 19, section 19.1
Run: python -m ch19.demo 1
"""
import argparse
from ch19.interfaces import fixture

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("section", type=int, choices=[1])
    parser.parse_args()
    for row in fixture("ledger.json"):
        print(row["invoice"], "face", row["face"], "paid", row["paid"],
              "credit", row["credit"], "refunded", row["refunded"])
