"""Compare the exact strings P7 and P07 at the model boundary.
Book: Chapter 1, section 1.4
Run: python -m ch01.solutions.change
"""
from ch01.demo import send


if __name__ == "__main__":
    for code in ["P7", "P07"]:
        print(send(code))
