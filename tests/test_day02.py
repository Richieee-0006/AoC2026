from _02_12_2026 import star1, star2

SAMPLE = {"obbvb": 16, "roygbv": 11, "vbgyor": 30, "vvvvvv": 35}


def test_star1_sample() -> None:
    for key, value in SAMPLE.items():
        assert star1.solve(key) == value


# def test_star2_sample() -> None:
#     keys = list(star2.process_data(SAMPLE, "sorted").keys())
#     assert star2.calc_output(keys[:3]) == 193050
