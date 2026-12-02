from functools import reduce


def first():
    with open("./input.txt") as file:
        vals_map: dict[int, int] = {}
        for val in map(lambda x: int(x.strip()), file.readlines()):
            if val not in vals_map:
                vals_map[val] = 0
            else:
                vals_map[val] += 1

        vals: list[int] = []
        for _ in range(3):
            key, _ = max(*list(vals_map.items()), key=lambda item: item[1])
            vals.append(key)
            del vals_map[key]

        print(reduce(lambda acc, x: acc * x, vals, 1))


first()


def second():
    with open("./input.txt") as file:
        vals_map: dict[int, int] = {}
        for val in map(lambda x: int(x.strip()), file.readlines()):
            if val not in vals_map:
                vals_map[val] = 0
            else:
                vals_map[val] += 1

        vals: list[int] = []
        for _ in range(3):
            key, _ = min(*list(vals_map.items()), key=lambda item: item[1])
            vals.append(key)
            del vals_map[key]

        print(reduce(lambda acc, x: acc * x, vals, 1))


second()
