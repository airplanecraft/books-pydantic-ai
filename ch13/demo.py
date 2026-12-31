"""Run the four independent comparisons.
Book: Chapter 13, section 13.1
Run: python -m ch13.demo 1
"""
import sys

from ch13.lab import SLIP, WORDS, SENSES, prepare, show


def main(case):
    if case == "1":
        for term in ("credit", "reserve"):
            show(prepare(dict(SLIP, term=term), WORDS, delegate=False))
    elif case == "2":
        show(prepare(SLIP, WORDS))
    elif case == "3":
        show(prepare(SLIP, WORDS, fail=True))
    elif case == "4":
        before = prepare(SLIP, WORDS)
        restored = {**WORDS, **SENSES}
        after = prepare(SLIP, restored, delegate=False)
        show(before)
        show(after)
        print("same output:", before.output == after.output)
    else:
        raise SystemExit("Choose 1, 2, 3 or 4.")


if __name__ == "__main__":
    main(sys.argv[1])
