import pytest

from _03_12_2026 import star1, star2

SAMPLES_STAR1: list[tuple[list[str], int]] = [
    (
        [
            "#...#",
            ".....",
            ".....",
            ".....",
            "#...#",
        ],
        1,
    ),
    (
        [
            ".#..#",
            ".....",
            ".....",
            ".#..#",
            ".....",
        ],
        1,
    ),
    (
        [
            ".....",
            ".....",
            ".##..",
            ".##..",
            ".....",
        ],
        1,
    ),
    (
        [
            "#.###",
            ".##.#",
            "##.##",
            ".#.#.",
            ".##.#",
        ],
        1,
    ),
    (
        [
            "#..#",
            ".##.",
            ".##.",
            "#..#",
        ],
        2,
    ),
    (
        [
            "#...#",
            ".....",
            "..#.#",
            ".....",
            "#.#.#",
        ],
        2,
    ),
    (
        [
            "#...#..",
            ".......",
            "..#...#",
            ".......",
            "#...#..",
            ".......",
            "..#...#",
        ],
        2,
    ),
    (
        [
            ".##..",
            ".##.#",
            ".....",
            "#.##.",
            "..##.",
        ],
        2,
    ),
    (
        [
            "#.#.#",
            ".....",
            "#.#.#",
            ".....",
            "#.#.#",
        ],
        5,
    ),
    (
        [
            "#####",
            "#####",
            "#####",
            "#####",
            "#####",
        ],
        30,
    ),
]
SAMPLES_STAR2: list[tuple[list[str], int]] = []


@pytest.mark.parametrize(("program", "expected"), SAMPLES_STAR1)
def test_star1_sample(program: list[str], expected: int) -> None:
    assert star1.solve(program) == expected


@pytest.mark.parametrize(("program", "expected"), SAMPLES_STAR2)
def test_star2_sample(program: list[str], expected: int) -> None:
    assert star2.solve(program) == expected
