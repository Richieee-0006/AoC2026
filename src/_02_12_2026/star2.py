from enum import Enum
from pathlib import Path

from .star1 import solve as star1

INPUT_PATH = Path(__file__).resolve().parents[2] / "inputs" / "02-12-2026.txt"


class Colors(Enum):
    R = 6
    O = 1
    Y = 2
    G = 3
    B = 4
    V = 5


def solve(source: str | None = None, *, string: bool = 0) -> str | int:
    assert isinstance(source, str), "Need string"

    rearanged = "".join(sorted(source, key=lambda char: Colors[char.upper].value))

    return rearanged if bool else star1(rearanged)


def main() -> None:
    print(solve("rrbbyy", string=1))


if __name__ == "__main__":
    main()
