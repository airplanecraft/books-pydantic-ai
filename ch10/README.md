# Message history across tasks

From the companion root, run `uv run --frozen --offline python -m ch10.check --starter`. In that directory run `uv run --frozen --offline python -m ch10.demo 1`, changing the section number through 4. Each experiment builds its own synthetic desk and runs a local FunctionModel. The starter includes two prompts and one invoice. Finish archive_history in task.py and run `uv run --frozen --offline python -m ch10.check`. The independent reference runs are `uv run --frozen --offline python -m ch10.solutions.archive` and `uv run --frozen --offline python -m ch10.solutions.meter`.

- `lab.py` (Listing 10.1)
- `lab.py` (Listing 10.2)
- `lab.py` (Listing 10.3)
