"""Run one comparison from the chapter.
Book: Chapter 14, section 14.1
Run: python -m ch14.demo 1
"""
import asyncio
import sys

from ch14.lab import SERVER, inspect, local_lookup


async def main(case):
    if case == "1":
        print("local answer:", local_lookup("posted"))
    elif case == "2":
        await inspect(discover=False, call=False)
    elif case == "3":
        await inspect()
    elif case == "4":
        await inspect(SERVER.with_name("missing_server.py"))
        await inspect()
    else:
        raise SystemExit("Choose 1, 2, 3 or 4.")


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1]))
