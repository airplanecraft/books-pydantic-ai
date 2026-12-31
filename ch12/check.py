"""Check the starting environment or the reader's index rule.
Book: Chapter 12, section 12.1
Run: python -m ch12.check --starter
"""
import argparse
import asyncio

from ch12.lab import whole_reply
from ch12.solutions.archive import exercise
from ch12.task import index_entry


async def check(starter):
    if starter:
        assert await whole_reply() == "Open the receipt."
        print("local async agent ready")
    else:
        await exercise(index_entry)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", action="store_true")
    asyncio.run(check(parser.parse_args().starter))
