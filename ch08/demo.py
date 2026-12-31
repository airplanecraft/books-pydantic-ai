"""Run the chapter's four comparisons.
Book: Chapter 8, section 8.1
Run: python -m ch08.demo 1
"""
import sys
from ch08.lab import display, run


def main(case):
    first = ("I7", 2000)
    correct = ("I7", 4000)
    if case == "1":
        display(run([first], bound=False))
    elif case == "2":
        display(run([first, correct]))
    elif case == "3":
        display(run([first, first]))
    elif case == "4":
        result = run([correct])
        display(result)
        if result and result.cents > 2000:
            print("policy: exceeds available 2000 cents")
    else:
        raise SystemExit("Choose 1, 2, 3 or 4.")


if __name__ == "__main__":
    main(sys.argv[1])
