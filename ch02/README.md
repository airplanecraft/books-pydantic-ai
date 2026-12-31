# Python Type Hints and Pydantic Validation

Run from the unpacked billing-lab directory. Prefix each command below with
`uv run --frozen --offline`.

| File | Listing | Purpose | Command |
| --- | --- | --- | --- |
| models.py | 2.1 | Read the runtime type | `python -m ch02.demo 1` |
| models.py | 2.2 | Validate a charge | `python -m ch02.demo 2` |
| models.py | 2.3 | Compare missing, null and zero | `python -m ch02.demo 3` |
| models.py | 2.4 | Reject extra input | `python -m ch02.demo 4` |
| report.py | 2.5 | Read the error location and reason | `python -m ch02.demo 4` |
| task.py | 2.6 | Finish the stock rule | `python -m ch02.check` |

The first demo expects the saved Chapter 1 exercise. For the bundled input
use `python -m ch02.demo 1 --starter`; inspect it with `python -m ch02.check --starter`.
Expected after finishing the exercise: `stock checks passed`.
Reference answers: `python -m ch02.solutions.count` and
`python -m ch02.solutions.stock`. Reference checks: `python -m unittest ch02.test_cases`.

Start both routes with `python -m ch02.check --starter`. For the independent exercises, create ch02/booking.py and ch02/delivery.py. Their reference runs are `python -m ch02.solutions.count` (reservation defaults) and `python -m ch02.solutions.stock` (two delivery desks). The guided stock answer is ch02/stock_reference.py.

The success branch of inspect_record reads record.quantity. For bookings or deliveries, adapt that branch to the field your model actually defines.
