"""Compare two desks receiving the same delivery notice.
Book: Chapter 2, section 2.4
Run: python -m ch02.solutions.stock
"""
from pydantic import BaseModel, ConfigDict, ValidationError


class Dispatch(BaseModel):
    model_config = ConfigDict(strict=True)
    parcel: str
    minutes: int | None


class Audit(Dispatch):
    model_config = ConfigDict(strict=True, extra="forbid")


if __name__ == "__main__":
    for label, fields in (("unknown", {"minutes": None}), ("absent", {}),
                          ("note", {"minutes": 0, "dock": "west"}),
                          ("quoted", {"minutes": "0"})):
        for desk in (Dispatch, Audit):
            try:
                record = desk.model_validate({"parcel": "D9", **fields})
                print(label, desk.__name__, record.minutes)
            except ValidationError as failure:
                problem = failure.errors()[0]
                print(label, desk.__name__, problem["loc"][0], problem["type"])
