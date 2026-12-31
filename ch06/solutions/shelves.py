"""Read delivery counts for two branches with one shelf number.
Book: Chapter 6, section 6.4
Run: python -m ch06.solutions.shelves
"""
from ch06.desk import Repository


def collect(rows, branches):
    repo = Repository(rows)
    counts = [repo.lookup(branch, "S2") for branch in branches]
    return counts, repo.reads


if __name__ == "__main__":
    for count in (8, 13):
        amounts, keys = collect({("east", "S2"): count, ("west", "S2"): 0},
                                ["west", "north", "east"])
        print(amounts, keys)
