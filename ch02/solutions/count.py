"""Check an optional reservation guest count.
Book: Chapter 2, section 2.3
Run: python -m ch02.solutions.count
"""
from pydantic import BaseModel, ConfigDict, ValidationError


class Booking(BaseModel):
    model_config = ConfigDict(strict=True)
    booking: str
    guests: int = 1


if __name__ == "__main__":
    for label, fields in (("absent", {}), ("zero", {"guests": 0}),
                          ("null", {"guests": None}), ("quoted", {"guests": "1"})):
        try:
            record = Booking.model_validate({"booking": "B8", **fields})
            print(label, record.guests)
        except ValidationError as failure:
            print(label, failure.errors()[0]["type"])
