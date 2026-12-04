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


def solve(source: str | None = None, *, string_out: bool = False) -> str | int:
    assert isinstance(source, str), "Need string"

    rearanged = "".join(
        sorted(source, key=lambda char: Colors[char.upper()].value, reverse=True)
    )
    print(source, "->", rearanged, "->", star1(rearanged))
    return rearanged if string_out else star1(rearanged)


def main() -> None:
    with open(INPUT_PATH, "r", encoding="UTF-8") as f:
        source = f.read().strip()
        print(solve(source, string_out=True))


if __name__ == "__main__":
    main()
