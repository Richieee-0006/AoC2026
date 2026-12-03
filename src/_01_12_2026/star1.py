from pathlib import Path
from typing import TypeAlias

INPUT_PATH = Path(__file__).resolve().parents[2] / "inputs" / "01-12-2026.txt"


class NotGut(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message

    def __str__(self) -> str:
        return f"Caught error: {self.message}"


IntDict: TypeAlias = dict[int, int]
Data: TypeAlias = list[int]
Choice: TypeAlias = str


def get_data(choice: Choice = "data") -> Data:
    with open(file=INPUT_PATH, mode="r", encoding="UTF-8") as file:
        data: Data = [int(_.strip()) for _ in file]
    puzzle_input: Data = [
        57,
        57,
        55,
        57,
        76,
        78,
        57,
        45,
        43,
        78,
        43,
        76,
        43,
        78,
        57,
        45,
        57,
        76,
        43,
        43,
        76,
    ]
    match choice:
        case "puzzle":
            return puzzle_input
        case "data":
            return data
        case _:
            raise NotGut("Data issue!")


def process_data(data: Data | None, choice: Choice = "sorted") -> IntDict:
    assert data, "Wrong data!"
    counter: IntDict = {}
    for number in data:
        if number not in counter:
            counter[number] = 1
        else:
            counter[number] += 1
    counter_sorted: IntDict = {
        k: v for k, v in sorted(counter.items(), key=lambda item: item[1])
    }
    match choice:
        case "counter":
            return counter
        case "sorted":
            return counter_sorted
        case _:
            raise NotGut("Not gut, process_data failed")


def calc_output(array: list[int]) -> int:
    product = 1
    for _ in list(array):
        product *= _
    return product


def main() -> None:
    print(calc_output(list(process_data(get_data("data"), "sorted").keys())[-3:]))


if __name__ == "__main__":
    main()
