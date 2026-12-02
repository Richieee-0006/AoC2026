from first import calc_output, get_data, process_data

if __name__ == "__main__":
    print(calc_output(list(process_data(get_data("data"), "sorted").keys())[-3:]))
    print(calc_output(list(process_data(get_data("data"), "sorted").keys())[:3]))
