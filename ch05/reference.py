"""Reference policy for the open-request exercise.
Book: Chapter 5, section 5.4
Run: python -m ch05.check
"""
def follow_up(option: str, cents: int | None) -> str:
    if option == "decline":
        return "stop"
    if option not in ("by", "to"):
        return "ask target"
    if cents is None:
        return "ask amount"
    return "ready"
