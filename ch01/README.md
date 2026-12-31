# Your first local Agent

Extract billing-lab.zip and open its billing-lab directory in a terminal. Run the installation steps in section 1.2 before the offline commands below. All commands start at the lab root.

```sh
uv python install 3.12
uv sync --frozen
uv run --frozen --offline python doctor.py
uv run --frozen --offline python -m ch01.check --starter
uv run --frozen --offline python -m ch01.demo 1
uv run --frozen --offline python -m ch01.demo 2
uv run --frozen --offline python -m ch01.demo 3
```

Change the string in ch01/input.json from P07 to P8. Save and repeat demo 3. Generate the independent pair and try the bin example.

```sh
uv run --frozen --offline python -m ch01.demo 3
uv run --frozen --offline python -m ch01.demo 4
uv run --frozen --offline python -m ch01.practice
```

Complete choose in ch01/task.py. Save it before running these checks.

```sh
uv run --frozen --offline python -m ch01.task
uv run --frozen --offline python -m ch01.check
```

Keep work/ch01/request.json for chapter 2. After your attempt, compare ch01/solution.py and try the two exercise solutions.

```sh
uv run --frozen --offline python -m ch01.solutions.change
uv run --frozen --offline python -m ch01.solutions.parcels
uv run --frozen --offline python -m unittest ch01.test_selection
```

| Source | Listing |
|---|---|
| demo.py | 1.1 |
| demo.py | 1.2 |
| practice.py | 1.3 |
| task.py | 1.4 |

Run your own selector for the parcel exercise from the lab root.

```sh
uv run --frozen --offline python -m ch01.parcel_task
```

The practice records have unique user codes. If two requests can share a code, establish a rule for duplicates before selecting a row.
