"""Run the submitted assessment against both editions.
Book: Chapter 20, section 20.3
Run: python -m ch20.compare
"""
import json
from ch20.interfaces import Calendar, fixture
from ch20.task import assess


# region: pair
def compare():
    request = fixture("request.json")
    dates = fixture("dates.json")
    for edition in ("spring-a", "spring-b"):
        calendar = Calendar("WEST", edition)
        report = assess(request, dates, calendar)
        print(json.dumps({
            "edition_requested": edition,
            "evidence_returned": report["evidence_version"],
            "reason": report["reason"],
            "observed_access": calendar.access,
        }, indent=2))
# endregion


if __name__ == "__main__":
    compare()
