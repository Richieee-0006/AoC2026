# Advent of Code 2026

Single `uv` project with daily modules under `src/_{dd}_{mm}_{rrrr}/`, split into `star1.py` and `star2.py`.

## Structure

```text
AoC2026/
├── pyproject.toml          # single uv project (scripts: day1, day2, ...)
├── .python-version
├── README.md
├── .gitignore
├── inputs/                 # local puzzle inputs (gitignored)
├── src/
│   ├── _01_12_2026/
│   │   ├── __init__.py
│   │   ├── cli.py
│   │   ├── star1.py
│   │   └── star2.py
│   └── _02_12_2026/
│       ├── __init__.py
│       ├── cli.py
│       ├── star1.py
│       └── star2.py
└── tests/
```

## Usage

```bash
# Sync dependencies + dev tools (pytest, ruff)
uv sync

# Run Day 1
uv run day1 star1
uv run day1 star2

# Run Day 2
uv run day2 star1
uv run day2 star2

# Lint & test
uv run ruff check
uv run pytest
```

## Add a new day

1. Create `src/_03_12_2026/` with `__init__.py`, `star1.py`, `star2.py`, and copy `cli.py` (update `day2` -> `day3`).
2. Add `day3 = "_03_12_2026.cli:main"` under `[project.scripts]` in `pyproject.toml`.
3. Run `uv sync` and `uv run day3 star1`.

## Upload na GitHub

```bash
gfull
```

`.venv/` a `inputs/` jsou v `.gitignore`, `uv.lock` se nahrává pro reprodukovatelné prostředí.
