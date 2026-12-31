"""Release fixed event codes for two library failures.
Book: Chapter 18, section 18.4
Run: python -m ch18.solutions.library
"""
from enum import Enum


class Reason(Enum):
    OFFLINE = "reader_offline"
    DAMAGED = "tag_damaged"


def receipt(run, reason):
    if type(run) is not int or not isinstance(reason, Reason):
        raise ValueError("invalid receipt")
    return run, reason.value


for number, reason in [(7, Reason.OFFLINE), (8, Reason.DAMAGED)]:
    row = receipt(number, reason)
    print(*row)
try:
    receipt(9, "SYNTHETIC-PATRON")
except ValueError:
    print("unknown reason withheld")
else:
    raise AssertionError("free text accepted")
