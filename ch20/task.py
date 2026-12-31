"""Write your scheduling decision here.
Book: Chapter 20, section 20.4
Run: python -m ch20.task
"""
from ch20.interfaces import Calendar, fixture


# region: entry
def assess(request, dates, calendar):
    raise NotImplementedError("Implement assess in ch20/task.py.")
# endregion


if __name__ == "__main__":
    import json

    try:
        report = assess(fixture("request.json"), fixture("dates.json"),
                        Calendar("WEST", "spring-a"))
    except NotImplementedError as error:
        raise SystemExit(str(error)) from None
    print(json.dumps(report, sort_keys=True))
