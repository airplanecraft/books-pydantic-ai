"""Display the public calendar input.
Book: Chapter 20, section 20.1
Run: python -m ch20.demo 1
"""
import argparse
from ch20.interfaces import fixture


def inspect():
    dates = fixture("dates.json")
    print(fixture("request.json")["text"])
    print(dates["instant"], dates["local_today"])
    for day, week, weekday in dates["days"]:
        print(day, week, weekday)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("section", type=int, choices=[1])
    parser.parse_args()
    inspect()
