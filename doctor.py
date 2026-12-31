"""Check the local interpreter and locked libraries.
Book: Chapter 1, section 1.2
Run: python doctor.py
"""
from importlib.metadata import version
import sys

if sys.version_info[:2] != (3, 12):
    raise SystemExit("Use Python 3.12. Run uv sync --frozen at the project root.")
for package, expected in [("pydantic-ai-slim", "2.85.0"), ("pydantic", "2.14.4")]:
    if version(package) != expected:
        raise SystemExit(f"Restore {package} with uv sync --frozen.")
    print(package, expected)
print(f"Python {sys.version.split()[0]} | local exercises | no provider key required")
