from first import calc_output, get_data, process_data


def main() -> None:
    print(calc_output(list(process_data(get_data("data"), "sorted").keys())[-3:]))


if __name__ == "__main__":
    main()
