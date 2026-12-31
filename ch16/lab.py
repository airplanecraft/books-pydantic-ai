"""Evaluate local decisions against independently specified answers.
Book: Chapter 16, section 16.2
Run: python -m ch16.demo 2
"""
import json
from pathlib import Path

from pydantic_evals import Case, Dataset
from pydantic_evals.evaluators import EqualsExpected

START = Path(__file__).parent / "starter"


def load():
    rows = json.loads((START / "cases.json").read_text())
    expected = json.loads((START / "expected.json").read_text())
    if rows.keys() != expected.keys():
        raise ValueError("Input and expected IDs differ")
    return rows, expected


# region: case
def named_case(name, inputs, expected):
    return Case(name=name, inputs=inputs, expected_output=expected)
# endregion


# region: dataset
def evaluate(cases, task):
    dataset = Dataset(name="review-boundary", cases=cases,
                      evaluators=[EqualsExpected()])
    return dataset.evaluate_sync(task, progress=False)
# endregion


# region: decisions
def strict(row):
    return "review" if row["requested"] < row["available"] else "hold"


def inclusive(row):
    return "review" if row["requested"] <= row["available"] else "hold"
# endregion


def all_hold(row):
    return "hold"


# region: audit
def inspect_report(report, expected):
    if report.failures:
        raise ValueError("Task execution failed")
    ids = [case.name for case in report.cases]
    if not expected or len(ids) != len(expected) or set(ids) != set(expected):
        raise ValueError("Incomplete or duplicate cases")
    for case in report.cases:
        assertion = case.assertions.get("EqualsExpected")
        if case.evaluator_failures or assertion is None:
            raise ValueError(f"{case.name}: missing or failed evaluator")
        if case.expected_output != expected[case.name]:
            raise ValueError(f"{case.name}: unexpected answer key")
    return {case.name: (case.output, case.assertions["EqualsExpected"].value)
            for case in report.cases}
# endregion


def run_set(task, ids):
    rows, expected = load()
    key = {name: expected[name] for name in ids}
    cases = [named_case(name, rows[name], key[name]) for name in ids]
    return inspect_report(evaluate(cases, task), key)


def summarize(task, ids):
    results = run_set(task, ids)
    for name, (output, passed) in results.items():
        print(f"{name}: {output} {'PASS' if passed else 'FAIL'}")
    print(f"matched={sum(passed for _, passed in results.values())}/{len(results)}")
