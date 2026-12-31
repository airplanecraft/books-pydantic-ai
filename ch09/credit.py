"""Try a credit amount without editing the ledger.
Book: Chapter 9, section 9.1
Run: python -m ch09.credit 8000
"""
import argparse
from ch09.lab import fixture, import_row


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("credit", type=int)
    args = parser.parse_args()
    print(import_row(fixture(credit=args.credit)).credit)
