# Advent of Code 2026

Per-day `uv` workspace projects under `src/{dd-mm-rrrr}/`, split into `star1.py` and `star2.py`.

## Structure

```text
AoC2026/
├── pyproject.toml          # uv workspace root
├── .python-version
├── README.md
├── .gitignore
├── inputs/                 # local puzzle inputs (gitignored)
├── src/
│   ├── 01-12-2026/
│   │   ├── pyproject.toml
│   │   └── first/
│   │       ├── __init__.py
│   │       ├── first.py
│   │       ├── star1.py
│   │       └── star2.py
│   └── 02-12-2026/
│       ├── pyproject.toml
│       └── src/_02_12_2026/
│           ├── __init__.py
│           ├── star1.py
│           └── star2.py
└── tests/
```

## Usage

```bash
# Sync workspace + dev tools (pytest, ruff)
uv sync --all-packages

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

```bash
uv init --package src/03-12-2026
touch src/03-12-2026/src/_03_12_2026/star1.py src/03-12-2026/src/_03_12_2026/star2.py
uv sync --all-packages
```

Workspace members use `src/*`, so new day packages are picked up automatically.

## Upload na GitHub

```bash
git status -s
git add pyproject.toml uv.lock src/ tests/
git commit -m "feat: add day 2"
git push AoC2026 main
```

`.venv/` a `inputs/` jsou v `.gitignore`, `uv.lock` se nahrává pro reprodukovatelné prostředí.
