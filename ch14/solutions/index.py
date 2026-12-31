"""Inventory a museum tool catalog without querying a record.
Book: Chapter 14, section 14.3
Run: python -m ch14.solutions.index
"""
import asyncio
from ch14.lab import inspect

if __name__ == "__main__":
    asyncio.run(inspect(call=False))
