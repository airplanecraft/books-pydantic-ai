"""Check the independent starting files.
Book: Chapter 14, section 14.1
Run: python -m ch14.check --starter
"""
import argparse
from ch14.lab import SERVER, local_lookup

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", action="store_true", required=True)
    parser.parse_args()
    assert SERVER.is_file() and local_lookup("posted") == "entered in the ledger"
    print("PASS: bundled server located; local posted entry available")
