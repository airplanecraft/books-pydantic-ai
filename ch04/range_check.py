"""Compare two declarations with identical incoming seat values.
Book: Chapter 4, section 4.2
Run: python -m ch04.range_check
"""
from pydantic import Field, ValidationError

from ch04.lab import Draft


# region: bounded
class SeatDraft(Draft):
    seats: int = Field(ge=0)
# endregion


def report(model, value):
    try:
        record = model.model_validate({"code": "P07", "seats": value})
    except ValidationError as exc:
        return exc.errors()[0]["type"]
    return str(record.seats)


if __name__ == "__main__":
    for model in (Draft, SeatDraft):
        field = model.model_json_schema()["properties"]["seats"]
        print(model.__name__, "minimum", field.get("minimum"))
        for value in ("2", -1, 0, 2, 200):
            print(repr(value), report(model, value))
