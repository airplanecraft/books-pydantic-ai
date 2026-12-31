"""Check the starter or check the saved request and selection function.
Book: Chapter 1, section 1.4
Run: python -m ch01.check
"""
import argparse
import json
from pathlib import Path

from .task import choose


def verify(directory: Path) -> None:
    rows = json.loads((directory / "records.json").read_text())
    expected = [{"user": code, "reply": "ready"} for code in ["P8", "P07"]]
    if rows != expected:
        raise ValueError("Restore fixed records with ch01.demo 4.")
    request = json.loads((directory / "request.json").read_text())
    if request != {"code": "P07", "source": "exercise", "schema_version": 1}:
        raise ValueError("Wrong saved request. Fix choose and rerun ch01.task.")
    if type(request["schema_version"]) is not int:
        raise ValueError("schema_version must be an integer.")
    different_reply = [{"user": "B12", "reply": "held"}, {"user": "B9", "reply": "queued"}]
    for sample, target in [(rows[::-1], "P07"), (rows, "P8"), (different_reply, "B9")]:
        selected = choose(sample, target)
        if selected != next(row for row in sample if row["user"] == target):
            raise ValueError("Selection failed after changing order or target.")
    try:
        choose(different_reply, "B5")
    except ValueError:
        pass
    else:
        raise ValueError("A missing target must raise ValueError.")
    print("pass: saved request, reordered rows, new target and reply, missing target")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", action="store_true")
    if parser.parse_args().starter:
        path = Path(__file__).parent / "starter/input.json"
        if json.loads(path.read_text()) != {"code": "P07"}:
            raise SystemExit("Restore the starter from the ZIP.")
        print("starter: P07")
        return
    try:
        verify(Path("work/ch01"))
    except FileNotFoundError as error:
        raise SystemExit(f"Missing {error.filename}. Run ch01.demo 4, then ch01.task.")
    except (KeyError, IndexError, TypeError, ValueError, NotImplementedError) as error:
        raise SystemExit(str(error))


if __name__ == "__main__":
    main()
