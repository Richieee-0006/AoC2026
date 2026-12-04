import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
YEAR = 2026

CLI_TEMPLATE = '''import os
import sys
from pathlib import Path

from . import star1, star2

STARS = {{"star1": star1.main, "star2": star2.main}}


def main() -> None:
    fn = STARS.get(sys.argv[1] if len(sys.argv) > 1 else "")
    if fn is None:
        sys.exit("Usage: day{day} <star1|star2>")
    os.chdir(Path(__file__).resolve().parent)
    fn()
'''

STAR_TEMPLATE = '''from pathlib import Path

INPUT_PATH = Path(__file__).resolve().parents[2] / "inputs" / "{dd}-12-{year}.txt"


def solve(source: str) -> int:
    raise NotImplementedError


def main() -> None:
    with open(INPUT_PATH, "r", encoding="UTF-8") as f:
        source = f.read().strip()
        print(solve(source))


if __name__ == "__main__":
    main()
'''

TEST_TEMPLATE = '''import pytest

from _{dd}_12_{year} import star1, star2

SAMPLES_STAR1: list[tuple[str, int]] = []
SAMPLES_STAR2: list[tuple[str, int]] = []


@pytest.mark.parametrize(("program", "expected"), SAMPLES_STAR1)
def test_star1_sample(program: str, expected: int) -> None:
    assert star1.solve(program) == expected


@pytest.mark.parametrize(("program", "expected"), SAMPLES_STAR2)
def test_star2_sample(program: str, expected: int) -> None:
    assert star2.solve(program) == expected
'''


def _register_script(day: int, pkg: str) -> None:
    pyproject = ROOT / "pyproject.toml"
    text = pyproject.read_text(encoding="UTF-8")
    entry = f'day{day} = "{pkg}.cli:main"'
    if re.search(rf"^day{day}\s*=", text, re.MULTILINE):
        return
    pattern = re.compile(r"(\[project\.scripts\]\n(?:[^\[]*))", re.MULTILINE)
    match = pattern.search(text)
    if not match:
        sys.exit("Missing [project.scripts] in pyproject.toml")
    block = match.group(1).rstrip("\n")
    updated = text[: match.start()] + f"{block}\n{entry}\n\n" + text[match.end() :]
    pyproject.write_text(updated, encoding="UTF-8")


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        sys.exit("Usage: new-day <1-25>")
    day = int(sys.argv[1])
    if not 1 <= day <= 25:
        sys.exit("Day must be between 1 and 25")

    dd = f"{day:02d}"
    pkg = f"_{dd}_12_{YEAR}"
    pkg_dir = ROOT / "src" / pkg
    if pkg_dir.exists():
        sys.exit(f"{pkg_dir.relative_to(ROOT)} already exists")

    pkg_dir.mkdir(parents=True)
    (pkg_dir / "__init__.py").write_text("", encoding="UTF-8")
    (pkg_dir / "cli.py").write_text(CLI_TEMPLATE.format(day=day), encoding="UTF-8")
    star_code = STAR_TEMPLATE.format(dd=dd, year=YEAR)
    (pkg_dir / "star1.py").write_text(star_code, encoding="UTF-8")
    (pkg_dir / "star2.py").write_text(star_code, encoding="UTF-8")

    input_file = ROOT / "inputs" / f"{dd}-12-{YEAR}.txt"
    input_file.parent.mkdir(parents=True, exist_ok=True)
    input_file.touch(exist_ok=True)

    test_file = ROOT / "tests" / f"test_day{dd}.py"
    if not test_file.exists():
        test_file.write_text(
            TEST_TEMPLATE.format(dd=dd, year=YEAR), encoding="UTF-8"
        )

    _register_script(day, pkg)
    subprocess.run(["uv", "sync"], cwd=ROOT, check=True)
    print(f"Created {pkg_dir.relative_to(ROOT)} — run: uv run day{day} star1")


if __name__ == "__main__":
    main()
