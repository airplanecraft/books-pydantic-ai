# Build a Read-Only Billing Assistant

Start in the extracted project root. Run each command with the prefix
`uv run --frozen --offline`.

| File | Listing | Purpose | Command |
| --- | --- | --- | --- |
| task.py | 19.1 | Implement import, decision and report delivery | `python -m ch19.task` |
| probes.py | 19.2 | Test a changed final record | `python -m ch19.probes import` |
| interfaces.py | 19.3 | Inspect the scoped query | `python -m ch19.check` |
| probes.py | 19.4 | Compare confirmation revisions | `python -m ch19.probes revision` |
| probes.py | 19.5 | Compare seat limits | `python -m ch19.probes limits` |
| probes.py | 19.6 | Test a conflicting replay | `python -m ch19.probes conflict` |

1. Run `python -m ch19.check --starter`, then `python -m ch19.demo 1` for a read-only inventory.
2. Complete the three functions in task.py. The unfinished starter raises NotImplementedError.
3. Run `python -m ch19.check` and `python -m ch19.task`. Repeat the task and inspect `work/ch19/B09.json` with `python -m ch19.inspect_report B09`.
4. Compare after your attempt using `python -m ch19.solutions.billing`. This command uses the same output directory and tests. The project handles sequential local replay.
5. For independent work, compare `python -m ch19.solutions.parking` and `python -m ch19.solutions.studio` with your solutions.
