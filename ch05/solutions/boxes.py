"""Route a submitted packing form with a zero or missing price.
Book: Chapter 5, section 5.4
Run: python -m ch05.solutions.boxes
"""
from ch05.gate import Draft, from_form


def run():
    for cents, count in ((0, 0), (None, 0), (0, "0")):
        draft = Draft(ticket="B2", intent="change", current=4, number=None, quoted_cents=cents)
        result = from_form(draft, "submit-B2", count)
        print(repr(count), cents, result.target if result else "open")


if __name__ == "__main__":
    run()
