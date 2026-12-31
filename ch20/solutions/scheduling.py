"""Assess a delivery change against fresh warehouse evidence.
Book: Chapter 20, section 20.4
Run: python -m ch20.check --reference
"""
from datetime import datetime


def next_wednesday(dates, warehouse):
    today = dates["local_today"].get(warehouse)
    weeks = [week for day, week, weekday in dates["days"] if day == today]
    if len(weeks) != 1:
        return None
    matches = [day for day, week, weekday in dates["days"]
               if week == weeks[0] + 1 and weekday == "Wed"]
    return matches[0] if len(matches) == 1 else None


def assess(request, dates, calendar):
    warehouse = request["warehouse"]
    confirmed = request["confirmation"]
    report = dict(run=request["run"], confirmation_version=None,
                  evidence_version=None, disposition="needs_confirmation",
                  reason="missing_confirmation", reads=0, budget="within_limit")
    if confirmed is None:
        return report
    report["confirmation_version"] = confirmed["version"]
    day = next_wednesday(dates, warehouse)
    observed = datetime.fromisoformat(request["observed_at"])
    instant = datetime.fromisoformat(dates["instant"])
    if (not day or observed.tzinfo is None or observed != instant
            or confirmed["warehouse"] != warehouse or confirmed["date"] != day):
        return dict(report, reason="confirmation_mismatch")
    if warehouse != request["proposal"]["warehouse"] or day != request["proposal"]["date"]:
        return dict(report, disposition="stopped", reason="proposal_mismatch")
    row = calendar.read(warehouse)
    report["reads"] = len(calendar.access)
    if row is None:
        return dict(report, disposition="unavailable", reason="no_scoped_row")
    report["evidence_version"] = calendar.edition
    if observed >= datetime.fromisoformat(row["valid_until"]):
        return dict(report, disposition="unavailable", reason="expired")
    if day not in row["open"]:
        return dict(report, disposition="manual_review", reason="closed")
    return dict(report, disposition="eligible_for_review", reason="open")


if __name__ == "__main__":
    from ch20.check import verify

    verify(assess)
