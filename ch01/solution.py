"""Save the request identified by its user content.
Book: Chapter 1, section 1.4
Run: python -m ch01.task
"""
import json
from pathlib import Path


# region: choose
def choose(rows: list[dict[str, str]], target: str) -> dict[str, str]:
    for row in rows:
        if row["user"] == target:
            return row
    raise ValueError("No matching request.")
# endregion


def main() -> None:
    directory = Path("work/ch01")
    try:
        rows = json.loads((directory / "records.json").read_text())
        selected = choose(rows, "P07")
        request = {"code": selected["user"], "source": "exercise", "schema_version": 1}
    except FileNotFoundError:
        raise SystemExit("Missing records. Run ch01.demo 4.")
    except (ValueError, KeyError, TypeError, NotImplementedError) as error:
        raise SystemExit(str(error))
    (directory / "request.json").write_text(json.dumps(request, indent=2) + "\n")
    print("saved work/ch01/request.json")


if __name__ == "__main__":
    main()
