# Async runs and streaming responses

Run these commands from the companion root. Every attempt uses a new local model and an in-memory display. No files from earlier chapters are needed.

```bash
uv run --frozen --offline python -m ch12.check --starter
uv run --frozen --offline python -m ch12.demo 1
uv run --frozen --offline python -m ch12.demo 2
uv run --frozen --offline python -m ch12.demo 3
uv run --frozen --offline python -m ch12.demo 4
uv run --frozen --offline python -m unittest ch12.test_cases
```

- `lab.py` (Listing 12.1) awaits a single completed reply.
- `lab.py` (Listing 12.2) supplies chunks and records source closure.
- `lab.py` (Listing 12.3) consumes a stream and admits a final record.
- `task.py` contains the archive-index exercise. Run `uv run --frozen --offline python -m ch12.check` after editing it.
- Run the two references with `uv run --frozen --offline python -m ch12.solutions.captions` and `uv run --frozen --offline python -m ch12.solutions.archive`.
