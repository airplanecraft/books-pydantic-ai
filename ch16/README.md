# Regression Datasets with Pydantic Evals

From the extracted billing-lab root, start with `uv run --frozen --offline python -m ch16.check --starter`.
For each command below use the same `uv run --frozen --offline` prefix.

| File | Listing | Purpose | Command |
| --- | --- | --- | --- |
| lab.py | 16.1 | Create a named example | `python -m ch16.demo 1` |
| lab.py | 16.2 | Apply an equality check | `python -m ch16.demo 2` |
| lab.py | 16.3 | Check that a report is usable | `python -m unittest ch16.test_cases` |
| lab.py | 16.4 | Compare amount policies | `python -m ch16.demo 4` |

Run the biased candidates with `python -m ch16.demo 3`. Check the inclusive candidate with `python -m ch16.check`.
The independent answers run with `python -m ch16.solutions.window` and `python -m ch16.solutions.holds`. The chapter uses local Python tasks.
