"""Finish the stock desk's intake rule.
Book: Chapter 2, section 2.4
Run: python -m ch02.check
"""
# region: stock
from pydantic import BaseModel, ConfigDict


class Stock(BaseModel):
    model_config = ConfigDict(strict=True)
    sku: str
    quantity: int
# endregion
