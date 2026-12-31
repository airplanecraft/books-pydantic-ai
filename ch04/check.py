"""Test the chapter entrance or the reader's dispatch comparison.
Book: Chapter 4, section 4.4
Run: python -m ch04.check --starter
"""
import argparse

from pydantic import BaseModel, ConfigDict
from ch04.lab import Draft, extract, scripted, ticket
from ch04.task import decision


class Dispatch(BaseModel):
    model_config = ConfigDict(strict=True)
    parcel: str
    dock: int


def check(compare):
    for parcel, predicted, dock, expected in (
        ("D08", "D08", 3, "match"), ("D08", "D8", 3, "hold"),
        ("X1", "X1", 0, "match"), ("X1", "X1", 7, "match"),
        ("X1", "Z9", 7, "hold"),
    ):
        result = compare({"parcel": parcel}, Dispatch(parcel=predicted, dock=dock))
        print(parcel, predicted, dock, result)
        if result != expected:
            raise SystemExit(f"Expected {expected}. Check ch04/task.py.")
    print("dispatch checks passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", action="store_true")
    if parser.parse_args().starter:
        source = ticket()
        fields = {"code": "P07", "seats": 2}
        draft = extract(scripted(fields, []), source["message"])
        assert isinstance(draft, Draft) and draft.code == source["code"]
        print("starter ready: local typed draft")
    else:
        check(decision)
