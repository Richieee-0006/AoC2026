import pytest

from _02_12_2026 import star1, star2

SAMPLES = [
    ("obbvb", 16),
    ("roygbv", 11),
    ("vbgyor", 30),
    ("vvvvvv", 35),
]

SAMPLES_2 = [
    ("rybryb", "rrbbyy", 32),
    ("vrvbvg", "rvvvbg", 33),
    ("groovyyoyo", None, 55),
    ("roygbvroygbvroygbv", None, 103),
]


@pytest.mark.parametrize(("program", "expected"), SAMPLES)
def test_star1_sample(program: str, expected: int) -> None:
    assert star1.solve(program) == expected


@pytest.mark.parametrize(("program", "rearranged", "expected"), SAMPLES_2)
def test_star2_sample(program: str, rearranged: str | None, expected: int) -> None:
    if rearranged is None:
        assert star2.solve(program) == expected
    else:
        assert (
            star2.solve(program, string_out=True) == rearranged
            and star2.solve(program) == expected
        )
