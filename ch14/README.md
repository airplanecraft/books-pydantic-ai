# Local MCP Tools over Standard Input and Output

Start in the unpacked billing-lab directory. Prefix each command with
`uv run --frozen --offline`.

| File | Listing | Purpose | Command |
| --- | --- | --- | --- |
| lab.py | 14.1 | Look up one local word | `python -m ch14.demo 1` |
| server.py | 14.2 | Register the glossary tool | `python -m ch14.demo 2` |
| lab.py | 14.3 | Open the local transport | `python -m ch14.demo 2` |
| lab.py | 14.4 | Read the advertised names | `python -m ch14.demo 3` |
| lab.py | 14.5 | Send the word to the child | `python -m ch14.demo 3` |

Check the starting files with `python -m ch14.check --starter`. Use
`python -m ch14.demo 4` for a missing script and a repaired run.
Independent reference runs are `python -m ch14.solutions.index` and
`python -m ch14.solutions.triage`. Run all checks with
`python -m unittest ch14.test_cases`. Each client cleans up
its temporary directory, including the child process evidence.
