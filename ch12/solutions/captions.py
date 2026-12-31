"""Check a caption display across two different packet layouts.
Book: Chapter 12, section 12.3
Run: python -m ch12.solutions.captions
"""
import asyncio

from ch12.lab import read_help


async def main():
    for pieces in [("Bay", " 4."), ("B", "ay ", "4", ".")]:
        for delta in (True, False):
            attempt = await read_help(pieces, delta=delta)
            assert attempt.closed and attempt.completed == ["Bay 4."]
            assert attempt.drafts[-1] == "Bay 4."
            print(len(pieces), delta, repr(attempt.completed[0]))


if __name__ == "__main__":
    asyncio.run(main())
