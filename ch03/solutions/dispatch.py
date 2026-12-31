"""Verify the settings received for two desks with different instructions.
Book: Chapter 3, section 3.2
Run: python -m ch03.solutions.dispatch
"""
from ch03.lab import Desk


def main():
    question = "Can parcel D12 leave today?"
    for instruction in ("Read the destination.", "Read the departure date."):
        desk = Desk(instruction)
        assert desk.route("local", question, 0.4) == "recorded"
        assert desk.receipts == [(instruction, question, 0.4)]
        print(*desk.receipts[0], sep=" | ")


if __name__ == "__main__":
    main()
