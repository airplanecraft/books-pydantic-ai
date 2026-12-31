"""Compare annotated arguments and checked billing records.
Book: Chapter 2, section 2.2
Run: python -m ch02.demo 2
"""
# region: hint
def quantity_type(quantity: int) -> str:
    return type(quantity).__name__
# endregion

# region: quantity
from pydantic import BaseModel, ConfigDict


class Charge(BaseModel):
    model_config = ConfigDict(strict=True)
    code: str
    quantity: int
# endregion


# region: nullable
class CountDue(Charge):
    quantity: int | None


class CountLater(Charge):
    quantity: int | None = None
# endregion


# region: closed
class ClosedCharge(Charge):
    model_config = ConfigDict(strict=True, extra="forbid")
# endregion
