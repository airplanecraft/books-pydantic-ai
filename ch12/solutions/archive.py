"""Index only a settled archive label.
Book: Chapter 12, section 12.4
Run: python -m ch12.solutions.archive
"""
import asyncio

from ch12.lab import read_help


def index_entry(attempt):
    if attempt.completed:
        return attempt.completed[0]
    return None


async def exercise(choose):
    for stop in (1, None):
        attempt = await read_help(("Box 8.",), stop_after=stop)
        entry = choose(attempt)
        assert attempt.closed and attempt.drafts == ["Box 8."]
        assert entry == (None if stop else "Box 8.")
        print("draft", repr(attempt.drafts[-1]), "index", repr(entry))


if __name__ == "__main__":
    asyncio.run(exercise(index_entry))
