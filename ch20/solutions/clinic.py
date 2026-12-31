"""Compare two pickup desks at the same instant.
Book: Chapter 20, section 20.4
Run: python -m ch20.solutions.clinic
"""
from ch20.interfaces import Calendar, fixture
from ch20.solutions.scheduling import assess


# region: clinic
def run():
    desk = "EAST"
    cases = [("2024-01-03", "2024-01-03"), ("2024-01-10", "2024-01-10"),
             ("2024-01-10", "2024-01-03")]
    for day, proposed in cases:
        request = fixture("request.json")
        request.update(warehouse=desk, run="P38")
        request["confirmation"].update(warehouse=desk, date=day)
        request["proposal"].update(warehouse=desk, date=proposed)
        port = Calendar(desk, "spring-a")
        report = assess(request, fixture("dates.json"), port)
        print(day, proposed, report["reason"], port.access)

# endregion

if __name__ == "__main__":
    run()
