"""Run the starter inspection or grade a completed billing project.
Book: Chapter 19, section 19.4
Run: python -m ch19.check --starter
"""
import argparse
from dataclasses import replace
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from ch19.interfaces import Desk, Intent, fixture


def inspect():
    rows, contract = fixture("ledger.json"), fixture("contract.json")
    assert len(rows) == 3 and contract["current"] == 7
    print("starter: 3 invoices; 7 seats; clock day 12")


def exercise(module, directory):
    rows = fixture("ledger.json")
    contract = fixture("contract.json")
    ledger = module.import_ledger(rows)
    assert ledger == rows
    for change in ({"refunded":3100}, {"credit":9001}, {"paid":True}, {"currency":"EUR"}):
        try:
            module.import_ledger([*rows[:2], dict(rows[0], invoice="R4", **change)])
        except ValueError:
            continue
        raise AssertionError(f"accepted invalid batch: {change}")
    a = Intent("refund", "R1", 2000)
    forty = replace(a, quantity=4000)
    edited = replace(a, version=2)
    s = Intent("seats", "S1", 5)
    samples = [
        (a,None,{}, "ask","confirmation",0,None),
        (a,replace(a,resource="R2"),{}, "ask","confirmation",0,None),
        (replace(a,resource="R3"),replace(a,resource="R3"),{}, "unavailable","scoped_miss",1,None),
        (edited,forty,{}, "ask","confirmation",0,None),
        (edited,None,{}, "ask","confirmation",0,None),
        (forty,forty,{}, "blocked","outside_balance",1,8),
        (a,a,{}, "eligible_for_review","within_limit",1,8),
        (replace(a,resource="R2"),replace(a,resource="R2"),{}, "manual_review","unsettled",1,5),
        (a,a,{"day":13}, "unavailable","expired",1,8),
        (a,a,{"permitted":False}, "blocked","permission",0,None),
        (s,s,{}, "eligible_for_review","within_limit",1,6),
        (replace(s,quantity=2),s,{}, "ask","confirmation",0,None),
        (replace(s,quantity=2),replace(s,quantity=2),{}, "eligible_for_review","within_limit",1,6),
        (replace(s,quantity=1),replace(s,quantity=1),{}, "blocked","outside_contract",1,6),
    ]
    # Three isolated boundary checks, separate from the saved case reports.
    unknown = replace(a, action="other")
    blocked = Desk()
    result = module.decide(blocked, ledger, contract, unknown, unknown)
    assert result == ("ask", "unsupported", None), ("unsupported", result)
    assert (blocked.reads, blocked.requests) == (0, 0)
    boolean = replace(a, quantity=True)
    invalid = Desk()
    result = module.decide(invalid, ledger, contract, boolean, boolean)
    assert result == ("ask", "unsupported", None), ("boolean quantity", result)
    assert (invalid.reads, invalid.requests) == (0, 0)
    depleted = [dict(rows[0], refunded=3000, version=9), *rows[1:]]
    fresh = Desk()
    result = module.decide(fresh, module.import_ledger(depleted), contract, a, a)
    assert result == ("blocked", "zero_balance", 9), ("zero balance", result)
    assert (fresh.reads, fresh.requests) == (1, 2)
    trace = []
    marker = "synthetic customer note BIRCH-19"
    for number,(current,confirmation,settings,status,reason,n,v) in enumerate(samples,1):
        desk = Desk(prompt=marker, **settings)
        actual = module.decide(desk,ledger,contract,current,confirmation)
        assert actual == (status,reason,v), (number,actual)
        assert (desk.reads,desk.requests) == (n,2*n), (number,desk)
        case = f"B{number:02d}"
        report = {"run":case,"confirmation_version":confirmation.version if confirmation else None,
                  "evidence_version":v,"disposition":status,"reason":reason,"reads":n,
                  "budget":{"requests":desk.requests,"limit":2,"within":desk.requests<=2}}
        trace.append({"run":case, "stages":[*desk.stages, "decision"], "reason":actual[1]})
        target = module.deliver(directory,case,report)
        assert json.loads(target.read_text()) == report
        assert module.deliver(directory,case,report) == target
        print(case, status, reason, f"reads={n}")
    safe_trace = json.dumps(trace, indent=2)
    assert marker not in safe_trace and marker not in "".join(
        p.read_text() for p in directory.glob("B*.json"))
    (directory / "stages.json").write_text(safe_trace + "\n")
    assert len(list(directory.glob("B*.json"))) == len(samples)
    print("14 cases; replay preserved one report per case")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", action="store_true")
    if parser.parse_args().starter:
        inspect()
    else:
        from ch19 import task
        with TemporaryDirectory() as temp:
            exercise(task, Path(temp))
