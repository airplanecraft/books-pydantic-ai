"""Select a bin by its label.
Book: Chapter 1, section 1.4
Run: python -m ch01.practice
"""
# region: bin
bins = [{"label": "A", "shelf": "upper"}, {"label": "B", "shelf": "lower"}]
def shelf_for(wanted: str) -> str:
    for item in bins:
        if item["label"] == wanted:
            return item["shelf"]
    raise ValueError("Unknown bin label.")


print(shelf_for("B"))
# endregion
