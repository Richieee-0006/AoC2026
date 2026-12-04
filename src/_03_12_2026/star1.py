from pathlib import Path

INPUT_PATH = Path(__file__).resolve().parents[2] / "inputs" / "03-12-2026.txt"


def solve(source: list[str]) -> int:
    raise NotImplementedError


def main() -> None:
    with open(INPUT_PATH, "r", encoding="UTF-8") as f:
        source = f.read().splitlines()
        print(solve(source))


if __name__ == "__main__":
    main()
