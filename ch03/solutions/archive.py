"""Read a verified archive slip even when the model desk is closed.
Book: Chapter 3, section 3.4
Run: python -m ch03.solutions.archive
"""
from ch03.lab import Desk


def archive(desk, provider, item):
    if isinstance(item, dict):
        return item["shelf"]
    return desk.route(provider, item)


def verify(route):
    desk = Desk()
    cases = [
        ("", {"shelf": "S04", "owner": "Lee"}, "S04", 0),
        ("", {"shelf": "S12", "owner": "Lee"}, "S12", 0),
        ("", {"shelf": "S04", "owner": "Kim"}, "S04", 0),
        ("", "Find my shelf.", "configuration required", 0),
        ("local", "Find my shelf.", "recorded", 1),
    ]
    for provider, item, expected, calls in cases:
        before = len(desk.receipts)
        result = route(desk, provider, item)
        delta = len(desk.receipts) - before
        assert (result, delta) == (expected, calls)
        print(f"{item!r} -> {result}; local_calls={delta}")


if __name__ == "__main__":
    verify(archive)
