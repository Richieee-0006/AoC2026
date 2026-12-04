import pytest

from _02_12_2026 import star1, star2

SAMPLE = "obbvb"


def test_star1_sample() -> None:
    assert star1.solve(SAMPLE) == 16


# def test_star2_sample() -> None:
#     keys = list(star2.process_data(SAMPLE, "sorted").keys())
#     assert star2.calc_output(keys[:3]) == 193050
