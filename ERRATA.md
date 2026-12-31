# Pydantic AI, Step by Step · Errata

First edition, December 2026. The lab snapshot is tagged `v2026.12`.

### December 31 · v2026.12.1

- Chapter 14, Section 14.3, page 191. Follow the first two print calls inside the block in Listing 14.4. They appear on separate lines with another statement between them.
- Chapter 15, Section 15.2, page 204. Compare the reads and evidence lists. The output also contains a model list.
- Chapter 20, page 273. The original reference solution compared the text of the observation and table timestamps. Both `2023-12-31T23:30:00Z` and `2024-01-01T00:30:00+01:00` describe the same instant. The updated solution parses both with Python's datetime.fromisoformat before comparing them. After completing the assignment, run the three additional reference checks from the lab directory.

```sh
uv run --frozen --offline python -m unittest ch20.test_instants
```

The original nine handoff cases are unchanged.

[Report a correction](https://github.com/airplanecraft/books-pydantic-ai/issues/new) with the section, file name, expected result and what you observed. For a lab, include the command and the output of `uv run --frozen --offline python doctor.py`. Remove credentials and personal or customer data before posting.
