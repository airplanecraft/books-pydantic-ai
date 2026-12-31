"""Keep a library shelf selector separate from the catalog of book titles.
Book: Chapter 11, section 11.4
Run: python -m ch11.solutions.shelf
"""
def location(card, selected, wanted, holdings, reads):
    if card != "staff" or wanted != selected:
        return "unavailable"
    reads.append(wanted)
    return holdings.get(wanted, "unavailable")


if __name__ == "__main__":
    for card, wanted in (("guest", "A3"), ("staff", "B2"), ("staff", "A3"), ("staff", "C1")):
        selected = "C1" if wanted == "C1" else "A3"
        reads = []
        result = location(card, selected, wanted, {"A3": "north shelf"}, reads)
        print(card, selected, wanted, result, reads)
        assert reads == ([wanted] if card == "staff" and selected == wanted else [])
        assert result == ("north shelf" if reads == ["A3"] else "unavailable")
