# Local Tracing with Logfire

From the extracted project root, run `uv run --frozen --offline python -m ch18.check --starter`.
Prefix the commands below with `uv run --frozen --offline`.

| File | Listing | Command | Observe |
| --- | --- | --- | --- |
| lab.py | 18.1 | `python -m ch18.demo 1` | Split two interleaved timelines |
| lab.py | 18.2 | `python -m ch18.demo 2` | Capture one healthy lookup in memory |
| lab.py | 18.3 | `python -m ch18.demo 3` | Join the failed operation to its parent |
| lab.py | 18.4 | `python -m ch18.demo 4` | Compare exception capture with and without a diagnostic listener |

Run `python -m ch18.check` for the full fixture comparison. Reference programs are `python -m ch18.solutions.dispatch` and `python -m ch18.solutions.library`.
