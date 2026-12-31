"""Run a numbered local experiment.
Book: Chapter 12, section 12.1
Run: python -m ch12.demo 1
"""
import argparse
import asyncio

from ch12.lab import read_help, whole_reply

PIECES = ("Open", " the receipt", ".")


def report(attempt):
    for draft in attempt.drafts:
        print("draft", repr(draft))
    print("closed", attempt.closed)
    print("completed", attempt.completed)
    print("interrupted", attempt.interrupted)


async def run(section):
    if section == 1:
        print("whole", await whole_reply())
    elif section == 2:
        report(await read_help(PIECES))
    elif section == 3:
        for delta in (True, False):
            print("delta", delta)
            report(await read_help(PIECES, delta=delta))
    else:
        print("first attempt")
        report(await read_help(PIECES, stop_after=2))
        print("fresh attempt")
        report(await read_help(PIECES))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("section", type=int, choices=range(1, 5))
    args = parser.parse_args()
    asyncio.run(run(args.section))
