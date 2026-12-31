"""Collect synthetic billing operations inside this process.
Book: Chapter 18, section 18.2
Run: python -m ch18.demo 2
"""
import json
import os
from pathlib import Path
from enum import Enum

from ch18 import attempts

PROMPT_MARK = "SYNTHETIC-PROMPT-314"
FAULT_MARK = "SYNTHETIC-FAULT-927"


class Event(Enum):
    START = "start"
    FOUND = "lookup_ok"
    UNAVAILABLE = "lookup_unavailable"


# region: events
def select_run(rows, run):
    return [event.value for number, event in rows if number == run]
# endregion


def configure():
    # The shared guard remains active. Enable only this process's local SDK.
    for key in list(os.environ):
        if key.startswith("OTEL_"):
            del os.environ[key]
    import logfire
    from opentelemetry.sdk.trace.export import SimpleSpanProcessor
    from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter

    # region: store
    store = InMemorySpanExporter()
    logfire.configure(send_to_logfire=False, console=False,
                      metrics=False,
                      additional_span_processors=[SimpleSpanProcessor(store)])
    logfire.instrument_pydantic_ai(include_content=False)
    # endregion
    return store


def collect(store, mode):
    import logfire
    from pydantic_ai import Agent
    from pydantic_ai.models.test import TestModel

    store.clear()
    agent = Agent(TestModel())
    desk = json.loads((Path(__file__).parent / "starter/desk.json").read_text())
    session = desk["session"]
    rows = [(41, Event.START)]

    @agent.tool_plain
    def lookup() -> str:
        if mode != "ok":
            rows.append((41, Event.UNAVAILABLE))
            reason = FAULT_MARK if mode in {"marked", "legacy"} else "fixture unavailable"
            raise RuntimeError(reason)
        assert desk["confirmed"]
        invoice, = (row for row in desk["invoices"] if row["account"] == session["account"]
                    and row["invoice"] == session["invoice"])
        rows.append((41, Event.FOUND))
        return str(invoice["cents"])

    try:
        agent.run_sync(PROMPT_MARK)
    except RuntimeError as error:
        expected = {"safe": "fixture unavailable", "marked": FAULT_MARK, "legacy": FAULT_MARK}
        if mode not in expected or str(error) != expected[mode]:
            raise
        if mode == "legacy":
            from opentelemetry import trace
            with trace.get_tracer("legacy").start_as_current_span("diagnostic") as span:
                span.record_exception(error)
    logfire.force_flush()
    spans = store.get_finished_spans()
    assert spans and not attempts
    return spans, rows


# region: parent
def tool_link(spans):
    by_id = {(s.context.trace_id, s.context.span_id): s for s in spans}
    tool, = (s for s in spans if s.attributes.get("gen_ai.tool.name") == "lookup"
             and s.attributes.get("gen_ai.operation.name") == "execute_tool")
    parent = by_id[(tool.context.trace_id, tool.parent.span_id)]
    return tool, parent
# endregion


# region: inspect
def contains(spans, marker):
    return any(marker in span.to_json() for span in spans)
# endregion
