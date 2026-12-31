From the billing-lab root, run `uv run --frozen --offline python -m ch09.check --starter`. Use `uv run --frozen --offline python -m ch09.demo 1` with section numbers 1 through 4. Edit task.py and run `uv run --frozen --offline python -m ch09.check` to check your limit function against starter/expected.json.

- lab.py (Listing 9.1)
- lab.py (Listing 9.2)
- lab.py (Listing 9.3)
- lab.py (Listing 9.4)

Use `uv run --frozen --offline python -m ch09.credit 8000` to inspect the admitted amount. Try 9100 to trigger the rejection.
