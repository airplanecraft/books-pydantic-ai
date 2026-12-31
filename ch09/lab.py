"""Read a single-currency synthetic ledger and produce a review recommendation.
Book: Chapter 9, section 9.1
Run: python -m ch09.demo 1
"""
import json
from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field
from typing import Literal


class Ledger(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    currency: Literal["USD"]
    face: int = Field(ge=0)
    paid: int = Field(ge=0)
    credit: int = Field(ge=0)
    refunded: int = Field(ge=0)
    observed: int | None = None
    calendar: str | None = None


def fixture(**changes):
    row = json.loads((Path(__file__).parent / "starter/ledger.json").read_text())
    return row | changes


# region: import
def import_row(raw):
    row = Ledger.model_validate(raw)
    if row.refunded > row.paid:
        raise ValueError("refund exceeds payment")
    if row.paid + row.credit > row.face:
        raise ValueError("payment and credit exceed face")
    return row
# endregion


# region: freshness
def usable(row, now, calendar):
    if row.observed is None or row.calendar != calendar:
        return False
    age = now - row.observed
    return 0 <= age <= 2
# endregion


# region: limit
def compare(request, remaining):
    if remaining == 0:
        return "zero_balance"
    if request > remaining:
        return "over_limit"
    return "eligible_for_review"
# endregion


# region: route
def decide(rows, request, now=50, calendar="desk-v1", limit=compare):
    if type(request) is not int or request <= 0:
        raise ValueError("expected confirmed positive integer cents")
    if len(rows) != 1 or not usable(rows[0], now, calendar):
        return "unavailable"
    row = rows[0]
    if row.paid + row.credit < row.face:
        return "manual_review"
    return limit(request, row.paid - row.refunded)
# endregion
