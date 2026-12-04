import pytest

from _02_12_2026 import star1

SAMPLES = [
    ("obbvb", 16),
    ("roygbv", 11),
    ("vbgyor", 30),
    ("vvvvvv", 35),
]


@pytest.mark.parametrize(("program", "expected"), SAMPLES)
def test_star1_sample(program: str, expected: int) -> None:
    assert star1.solve(program) == expected


# def test_star2_sample() -> None:
#     keys = list(star2.process_data(SAMPLE, "sorted").keys())
#     assert star2.calc_output(keys[:3]) == 193050
