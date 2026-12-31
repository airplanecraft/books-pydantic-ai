# Delegating Work to a Second Agent

From the unpacked billing-lab directory run
`uv run --frozen --offline python -m ch13.check --starter`.
All examples use a local FunctionModel. Prefix the following commands with
`uv run --frozen --offline`.

| File | Listing | Read | Command |
| --- | --- | --- | --- |
| lab.py | 13.1 | Lookup and absence | `python -m ch13.demo 1` |
| lab.py | 13.2 | Specialist input | `python -m ch13.demo 2` |
| lab.py | 13.3 | Failure handling | `python -m ch13.demo 3` |
| lab.py | 13.4 | Parent input | `python -m ch13.demo 4` |

Independent exercises use `ch13/archive.py` and `ch13/dispatch.py`. Reference
commands are `python -m ch13.solutions.archive` and
`python -m ch13.solutions.dispatch`.

Use `uv run --frozen --offline python -m ch13.outage` to check a dictionary hit during the simulated outage.
