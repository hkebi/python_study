# AGENTS.md

## Cursor Cloud specific instructions

### Overview

This is a Python study repository (`python_study`). It uses Python 3.12 with `pytest` for testing and `ruff` for linting/formatting.

### Virtual environment

The project uses a `.venv` virtual environment at the repository root. Activate it before running any commands:

```bash
source .venv/bin/activate
```

### Key commands

| Task | Command |
|------|---------|
| Lint | `ruff check .` |
| Format check | `ruff format --check .` |
| Tests | `pytest -v` |
| Run app | `python main.py` |

### Notes

- `python3.12-venv` system package is required (installed via `apt`) to create the virtual environment.
- All dev dependencies are listed in `requirements.txt`.
