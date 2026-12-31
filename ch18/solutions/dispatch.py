"""Find the failing branch when two operations share a label.
Book: Chapter 18, section 18.3
Run: python -m ch18.solutions.dispatch
"""
rows = [(8, 1, None, "dispatch", "open"), (8, 2, 1, "east", "open"),
        (8, 3, 1, "west", "open"), (8, 4, 3, "reserve", "error"),
        (8, 5, 2, "reserve", "ok"), (9, 3, None, "other", "open")]
index = {(trace, span): label for trace, span, _, label, _ in rows}
for trace, span, parent, label, state in rows:
    if label == "reserve" and state == "error":
        print("failed branch:", index[trace, parent])
