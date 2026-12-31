# Usage limits and provider failures

From the companion root, use the locked offline environment. The service is a local FunctionModel. All amounts in the P07 fixture are integer cents. The four count columns in expected.json are requests, reads, proposals and reports.

```sh
uv run --frozen --offline python -m ch17.check --starter
uv run --frozen --offline python -m ch17.demo 1
uv run --frozen --offline python -m ch17.demo 2
uv run --frozen --offline python -m ch17.demo 3
uv run --frozen --offline python -m ch17.demo 4
uv run --frozen --offline python -m unittest ch17.test_cases
```

- ch17/lab.py, Listing 17.1, supplies usage to the run and handles its result.
- ch17/lab.py, Listing 17.2, compares the proposal with the confirmation.
- ch17/store.py, Listing 17.3, checks for an existing report.
- ch17/store.py, Listing 17.4, records the report and completion together.

Each demo starts from a fresh fixture. Demo 4 reopens a temporary database between deliveries and removes it on exit. Exercise references are ch17/solutions/freight.py and ch17/solutions/recheck.py.
