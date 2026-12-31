# Chapter 11 · Toolsets and Permission Changes

From the companion repository root after the setup in Section 1.2:

```bash
uv run --frozen --offline python -m ch11.check --starter
uv run --frozen --offline python -m ch11.demo 1
uv run --frozen --offline python -m ch11.demo 2
uv run --frozen --offline python -m ch11.demo 3
uv run --frozen --offline python -m ch11.demo 4
uv run --frozen --offline python -m ch11.check
```

The last command checks your edit to ch11/task.py. The original stub fails the authorized positive case. Each demo loads a new synthetic desk. A receipt read is one call to Desk.fetch, including a miss.

- ch11/desk.py, Listing 11.1: register the two groups.
- ch11/desk.py, Listing 11.2: prefix and filter the catalog.
- ch11/desk.py, Listing 11.3: recheck current access before a read.
- ch11/task.py, Listing 11.4: complete the retained request handler.

Compare your own solution after attempting the exercises:

```bash
uv run --frozen --offline python -m ch11.solutions.retained
uv run --frozen --offline python -m ch11.solutions.transfer
uv run --frozen --offline python -m ch11.solutions.shelf
```
