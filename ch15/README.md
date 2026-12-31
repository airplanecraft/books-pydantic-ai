# Reproduce agent failures

From the project root run `uv run --frozen --offline python -m ch15.check --starter`. Run `ch15.demo` with section numbers 1 through 4. Run `ch15.check` for the full set. All records are local.

- `ch15/lab.py` — Listing 15.1, scripted responses
- `ch15/lab.py` — Listing 15.2, recording reads
- `ch15/lab.py` — Listing 15.3, request binding
- `ch15/check.py` — Listing 15.4, paired expectations
- `ch15/lab.py` — Listing 15.5, the decision rule

For comparison only, negative_example.py is the deliberately broken version of lab.py in Section 15.3. Keep lab.py as the working file.
