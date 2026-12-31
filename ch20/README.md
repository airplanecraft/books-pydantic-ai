# Delivery scheduling project

From the companion project root, run each command separately.

```sh
uv run --frozen --offline python -m ch20.check --starter
uv run --frozen --offline python -m ch20.demo 1
uv run --frozen --offline python -m ch20.task
```

The last command exits with an instruction until you implement the function. Leave the caller below it in place. Verify your submission and then run the references.

```sh
uv run --frozen --offline python -m ch20.check
uv run --frozen --offline python -m ch20.check --reference
uv run --frozen --offline python -m ch20.solutions.clinic
```

The first two successful checks save separate JSON reports in work/ch20. The calendar port records accesses in order. All inputs are synthetic local fixtures. The package has no calendar write operation.

- `ch20/interfaces.py` — Listing 20.1, the scoped calendar read.
- `ch20/task.py` — Listing 20.2, the submission entry.
- `starter/request.json` supplies an anonymous run, the original text, selected site, customer agreement, proposal and observed instant.
- `starter/dates.json` maps the instant to each desk's local day. The triples give a date, continuous week number and weekday.
- `starter/calendars.json` groups warehouse rows by edition. Each has a list of open dates and an exclusive expiry.
- `solutions/scheduling.py` and `solutions/clinic.py` are for comparison after your submission.
- `ch20/compare.py` — Listing 20.3, paired calendar editions.
- `ch20/receipt.py` — Listing 20.4, selection of saved reports by run.
- `ch20/solutions/clinic.py` — Listing 20.5, the clinic comparison.
