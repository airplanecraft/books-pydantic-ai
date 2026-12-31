"""Run two library desks against distinct catalogs.
Book: Chapter 6, section 6.4
Run: python -m ch06.solutions.borrow
"""
from ch06.desk import Desk, Repository, observe


def compare(first, second):
    for repo in (first, second, first):
        details, _ = observe("Use the other catalog.", Desk("town", "L3", repo))
        print(details)
    print("first reads", first.reads)
    print("second reads", second.reads)


if __name__ == "__main__":
    compare(Repository({("town", "L3"): 75}), Repository({}))
