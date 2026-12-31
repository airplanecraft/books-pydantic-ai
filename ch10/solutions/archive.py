"""Filter archive context.
Book: Chapter 10, section 10.4
Run: python -m ch10.solutions.archive
"""


def archive_history(saved, current, approved, messages):
    return messages if approved and saved == current else []


if __name__ == "__main__":
    from ch10.check import check_archive
    check_archive(archive_history)
    original = ("E", "box9", "scan", 4)
    other = ("E", "box9", "repair", 4)
    notes = ["rotate image"]
    faulty = notes if original[:2] == other[:2] else []
    protected = archive_history(original, other, True, notes)
    reopened = archive_history(original, original, True, notes)
    print("partial key", faulty)
    print("other job", protected)
    print("original job", reopened)
    assert faulty == reopened == notes and protected == []
