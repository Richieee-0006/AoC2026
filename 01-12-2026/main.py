with open(file="./data", mode="r", encoding="UTF-8") as file:
    data = [int(_.strip()) for _ in file]
puzzle_input = [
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
counter = {}
for number in data:
    if number not in counter:
        counter[number] = 1
    counter[number] += 1
counter_sorted = {k: v for k, v in sorted(counter.items(), key=lambda item: item[1])}

product = 1
for _ in tuple(counter_sorted.keys())[-3:]:
    product *= _
print(product)
