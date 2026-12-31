# Clarification and Explicit Confirmation

From billing-lab, prefix each command with `uv run --frozen --offline`.

| File | Listing | Action | Command |
| --- | --- | --- | --- |
| starter/draft.json | 5.1 | Read the supplied draft | `python -m ch05.check --starter` |
| gate.py | 5.2 | Route the intent | `python -m ch05.demo 1` |
| gate.py | 5.3 | Calculate both final counts | `python -m ch05.demo 2` |
| gate.py | 5.4 | Capture and save two independent choices | `python -m ch05.demo 3` |
| demo.py | — | Compare open requests and a form | `python -m ch05.demo 4` |
| task.py | 5.5 | Complete follow_up | `python -m ch05.check` |

Keep work/ch05/by.json and work/ch05/to.json for inspection. The last demo prints
`form: target=0 model_calls=0 invoice_reads=0`. The check without a flag
initially fails. The guided answer is reference.py. Reference exercises run
as `python -m ch05.solutions.rooms` and `python -m ch05.solutions.boxes`.
Run the unit checks with `python -m unittest ch05.test_cases`.
