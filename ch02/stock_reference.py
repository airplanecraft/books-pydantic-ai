"""Keep integer stock counts and reject unknown fields.
Book: Chapter 2, section 2.4
Run: python -m ch02.stock_reference
"""
from pydantic import BaseModel, ConfigDict


class Stock(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    sku: str
    quantity: int


if __name__ == "__main__":
    print(Stock.model_validate({"sku": "S9", "quantity": 0}))
