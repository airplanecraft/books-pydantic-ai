"""Check the reader's stock model using fresh inputs.
Book: Chapter 2, section 2.4
Run: python -m ch02.check
"""
import argparse

from ch02.demo import read_handoff
from ch02.report import inspect_record
from ch02.task import Stock
from pydantic import BaseModel


def check(model: type[BaseModel]) -> None:
    cases = [
        ({"sku": "A4", "quantity": 0}, "accept quantity=0"),
        ({"sku": "B1", "quantity": 7}, "accept quantity=7"),
        ({"sku": "C2"}, "reject quantity=missing"),
        ({"sku": "D6", "quantity": None}, "reject quantity=int_type"),
        ({"sku": "F9", "quantity": "0"}, "reject quantity=int_type"),
        ({"sku": "G3", "quantity": 0, "units": 8}, "reject units=extra_forbidden"),
    ]
    for row, expected in cases:
        result = inspect_record(model, row)
        print(row["sku"], result)
        if result != expected:
            raise SystemExit(f"Expected {expected}. Revisit ch02/task.py.")
    print("stock checks passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", action="store_true")
    if parser.parse_args().starter:
        read_handoff(True)
        print("starter ready. Use your saved request if you finished Section 1.4. Otherwise choose --starter in Section 2.1.")
    else:
        check(Stock)
