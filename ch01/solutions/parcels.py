"""Find a dispatch request even when replies match.
Book: Chapter 1, section 1.4
Run: python -m ch01.solutions.parcels
"""
from ch01.solution import choose


if __name__ == "__main__":
    records = [{"user": "D3", "reply": "queued"}, {"user": "D8", "reply": "queued"}]
    for rows in [records, records[::-1]]:
        for target in ["D3", "D8"]:
            print(choose(rows, target)["user"])
    try:
        choose(records, "D9")
    except ValueError as error:
        print(error)
