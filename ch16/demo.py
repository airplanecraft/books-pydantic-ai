"""Run a named case or compare candidate policies.
Book: Chapter 16, section 16.1
Run: python -m ch16.demo 1
"""
import argparse
from ch16.lab import all_hold, inclusive, strict, summarize

IDS = ("over", "inside", "equal")


def main(section):
    if section == 1:
        summarize(inclusive, ["equal"])
    elif section == 2:
        summarize(inclusive, IDS)
    elif section == 3:
        for ids in (["over"], IDS):
            print("all hold")
            summarize(all_hold, ids)
        print("all review")
        summarize(lambda row: "review", IDS)
    else:
        for task in (strict, inclusive):
            print(task.__name__)
            summarize(task, IDS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("section", type=int, choices=range(1, 5))
    main(parser.parse_args().section)
