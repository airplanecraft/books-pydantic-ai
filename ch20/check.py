"""Evaluate scheduling submissions through the public interface.
Book: Chapter 20, section 20.4
Run: python -m ch20.check --starter
"""
import argparse
import json
from copy import deepcopy
from pathlib import Path

from ch20.interfaces import Calendar, fixture


def verify(assess):
    cases = [
        ("D71", "wrong_date", "stopped", "proposal_mismatch", 0),
        ("D26", "wrong_site", "stopped", "proposal_mismatch", 0),
        ("D40", "unsigned", "needs_confirmation", "missing_confirmation", 0),
        ("D83", "normal", "eligible_for_review", "open", 1),
        ("D83", "revised", "manual_review", "closed", 1),
        ("D14", "scope_miss", "unavailable", "no_scoped_row", 1),
        ("D28", "expired", "unavailable", "expired", 1),
        ("D37", "east", "eligible_for_review", "open", 1),
        ("D54", "gap", "needs_confirmation", "confirmation_mismatch", 0),
    ]
    reports = []
    for run, condition, disposition, reason, reads in cases:
        req, dates = fixture("request.json"), fixture("dates.json")
        req["run"] = run
        warehouse = "EAST" if condition == "east" else "WEST"
        edition = "spring-b" if condition == "revised" else "spring-a"
        if condition == "wrong_date":
            req["proposal"]["date"] = "2024-01-10"
        elif condition == "wrong_site":
            req["proposal"]["warehouse"] = "EAST"
        elif condition == "unsigned":
            req["confirmation"] = None
        elif condition == "expired":
            req["observed_at"] = dates["instant"] = "2024-01-01T00:00:00Z"
        elif condition == "east":
            req["warehouse"] = warehouse
            for key in ("confirmation", "proposal"):
                req[key].update(warehouse=warehouse, date="2024-01-10")
        elif condition == "gap":
            dates["days"].remove(["2024-01-03", 411, "Wed"])
        port = Calendar("EAST" if condition == "scope_miss" else warehouse, edition)
        original = deepcopy((req, dates))
        report = assess(req, dates, port)
        expected = dict(run=run, confirmation_version=None if condition == "unsigned" else 3,
                        evidence_version=edition if reads and condition != "scope_miss" else None,
                        reads=reads, disposition=disposition, reason=reason, budget="within_limit")
        if report != expected or port.access != [[warehouse, edition]] * reads or (req, dates) != original:
            raise SystemExit(f"{condition}: expected {expected} and {reads} scoped reads, got {report}, {port.access}")
        reports.append(dict(report=report, access=port.access))
        print(run, condition, disposition, reason, reads)
    return reports


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--starter", action="store_true")
    group.add_argument("--reference", action="store_true")
    args = parser.parse_args()
    if args.starter:
        request, dates = fixture("request.json"), fixture("dates.json")
        assert request["observed_at"] == dates["instant"]
        assert set(fixture("calendars.json")) == {"spring-a", "spring-b"}
        print("ready: request, local dates, two calendar editions")
        return
    if args.reference:
        from ch20.solutions.scheduling import assess
    else:
        from ch20.task import assess
    try:
        reports = verify(assess)
    except NotImplementedError as error:
        raise SystemExit(str(error)) from None
    path = Path("work/ch20") / ("reference.json" if args.reference else "handoff.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(reports, indent=2) + "\n")
    print("saved", path.as_posix())


if __name__ == "__main__":
    main()
