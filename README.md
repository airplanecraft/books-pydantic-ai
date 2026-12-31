# Pydantic AI, Step by Step

Choose **Code → Download ZIP** on [GitHub](https://github.com/airplanecraft/books-pydantic-ai) and extract the archive, or clone this repository. The book calls the project folder `billing-lab`. For earlier downloads of `billing-lab.zip`, see [corrections](ERRATA.md) for the Chapter 20 update. Open a terminal in the directory containing this file. Follow Section 1.2 for installation and the [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/) if needed.

```sh
uv --version
uv python install 3.12
uv sync --frozen
uv run --frozen --offline python doctor.py
uv run --frozen --offline python -m ch01.check --starter
uv run --frozen --offline python -m ch01.demo 2
```

Use Python 3.12 with the locked dependencies. Initial installation needs internet access. The labs use fictional data and local model doubles. No provider account, API key or paid call is required.

## Carry your work into Chapter 2

Follow Sections 1.3 and 1.4. Save your selection function in ch01/task.py. From this folder run each line separately.

```sh
uv run --frozen --offline python -m ch01.demo 4
uv run --frozen --offline python -m ch01.task
uv run --frozen --offline python -m ch01.check
uv run --frozen --offline python -m ch02.check --starter
uv run --frozen --offline python -m ch02.demo 1
```

Your record lives in work/ch01/request.json. If the task fails, fix your function and rerun the task and check before continuing. To start Chapter 2 separately, use the supplied record.

```sh
uv run --frozen --offline python -m ch02.check --starter
uv run --frozen --offline python -m ch02.demo 1 --starter
```

Keep edits in a working copy. Extract the original ZIP into another folder to reset. Use the chapter READMEs to locate the examples. Try the exercises before consulting their reference files. Report unexpected behavior with the section, command and doctor output. Omit personal data and credentials.

The code is distributed under the MIT License. See LICENSE.
