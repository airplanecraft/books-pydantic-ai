"""Compare partial and complete repairs when both fields change.
Book: Chapter 8, section 8.3
Run: python -m ch08.two_fields
"""
from ch08.lab import display, run


# region: double
wrong = ("I9", 2000)
partial = ("I7", 2000)
match = ("I7", 4000)


def compare():
    print("repair one field")
    display(run([wrong, partial, match], retries=1))
    print("repair both fields")
    display(run([wrong, match], retries=1))
    print("allow a second correction")
    display(run([wrong, partial, match], retries=2))
# endregion


if __name__ == "__main__":
    compare()
