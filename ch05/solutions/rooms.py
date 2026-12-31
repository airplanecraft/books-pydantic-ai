"""Bind a room request to one of two offers.
Book: Chapter 5, section 5.4
Run: python -m ch05.solutions.rooms
"""
from ch05.gate import Choice, Draft, capture


def run():
    draft = Draft(ticket="R9", intent="change", current=8, number=3, quoted_cents=400)
    for offer, option in (("old", "by"), ("new", "by"), ("new", "to")):
        result = capture(draft, "new", Choice("guest-1", offer, option))
        print(offer, option, result.target if result else "open")


if __name__ == "__main__":
    run()
