"""Run the four confirmation experiments.
Book: Chapter 5, section 5.1
Run: python -m ch05.demo 1
"""
import argparse
from dataclasses import asdict
import json
from pathlib import Path

from .gate import Choice, Desk, Draft, candidates, capture, route, starter


def run(section: int) -> None:
    draft = starter()
    if section == 1:
        for intent in ("question", "change"):
            row = Draft.model_validate({**draft.model_dump(), "intent": intent})
            print(f"{row.ticket} intent={intent} route={route(row)}")
    elif section == 2:
        for option, target in sorted(candidates(draft).items()):
            print(f"{option} {draft.number}: target={target} seats")
        print("choice=absent snapshot=absent")
    elif section == 3:
        folder = Path("work/ch05")
        folder.mkdir(parents=True, exist_ok=True)
        for option in ("by", "to"):
            event = Choice(f"selection-{option}", "offer-1", option)
            result = capture(draft, "offer-1", event)
            path = folder / f"{option}.json"
            path.write_text(json.dumps(asdict(result), indent=2) + "\n")
            saved = json.loads(path.read_text())
            print(f"{path.as_posix()} event={saved['event_id']} target={saved['target']} cents={saved['cents']}")
    else:
        desk = Desk()
        offer = desk.scripted_draft()
        for name, option, cents in (("neither", "other", 600), ("no-price", "to", None),
                                    ("decline", "decline", 600)):
            row = Draft.model_validate({**offer.model_dump(), "quoted_cents": cents})
            result = desk.process_choice(row, Choice("event-4", "offer-1", option))
            print(f"{name}: {'open' if result is None else 'confirmed'} invoice_reads={desk.invoice_reads}")
        direct = Desk()
        result = direct.submit_form(draft, "submit-1", 0)
        print(f"form: target={result.target} model_calls={direct.model_calls} invoice_reads={direct.invoice_reads}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("section", type=int, choices=range(1, 5))
    run(parser.parse_args().section)
