# Account-scoped dependencies

From the companion repository root, run `uv run --frozen --offline python -m ch06.check --starter`. Run each numbered experiment with `uv run --frozen --offline python -m ch06.demo 1`, changing the last number through 4. These processes use a local TestModel and an in-memory read-only balance table. The example supplies its session. It does not implement login. Exercise answers live in solutions/shelves.py and solutions/borrow.py.

- `desk.py` (Listing 6.1)

- `desk.py` (Listing 6.2)

- `desk.py` (Listing 6.3)

- `desk.py` (Listing 6.4)

- `collision.py` (Listing 6.5). Run `uv run --frozen --offline python -m ch06.collision`.
