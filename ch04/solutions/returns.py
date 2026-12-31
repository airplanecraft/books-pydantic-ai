"""Compare the return code and the warehouse independently.
Book: Chapter 4, section 4.4
Run: python -m ch04.solutions.returns
"""
from pydantic import BaseModel, ConfigDict


class Return(BaseModel):
    model_config = ConfigDict(strict=True)
    item: str
    warehouse: str


def review(source, row):
    draft = Return.model_validate(row)
    for field in ("item", "warehouse"):
        if source[field] != getattr(draft, field):
            return "hold " + field
    return "match"


if __name__ == "__main__":
    source = {"item": "R02", "warehouse": "E"}
    for row, expected in ((source, "match"), ({**source, "item": "R2"}, "hold item"),
                          ({**source, "warehouse": "W"}, "hold warehouse")):
        result = review(source, row)
        assert result == expected
        print(result)
