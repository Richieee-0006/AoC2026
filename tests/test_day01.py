import pytest

from _01_12_2026 import star1, star2

SAMPLE = [
    57, 57, 55, 57, 76, 78, 57,
    45, 43, 78, 43, 76, 43, 78,
    57, 45, 57, 76, 43, 43, 76,
]


def test_star1_sample() -> None:
    keys = list(star1.process_data(SAMPLE, "sorted").keys())
    assert star1.calc_output(keys[-3:]) == 186276


def test_star2_sample() -> None:
    keys = list(star2.process_data(SAMPLE, "sorted").keys())
    assert star2.calc_output(keys[:3]) == 193050


def test_invalid_choice_raises() -> None:
    with pytest.raises(star1.NotGut):
        star1.process_data(SAMPLE, "invalid")
