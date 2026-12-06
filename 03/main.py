from typing import List, Tuple

type Forest = List[List[bool]]
type Position = Tuple[int, int]
type Square = Tuple[Position, Position, Position, Position]


def first(forest: Forest) -> int:
    count = 0
    for x in range(len(forest)):
        for y in range(len(forest[x])):
            x_inc, y_inc = x + 1, y + 1
            while x_inc < len(forest) and y_inc < len(forest[x_inc]):
                if (
                    forest[x][y]
                    and forest[x][y_inc]
                    and forest[x_inc][y]
                    and forest[x_inc][y_inc]
                ):
                    count += 1
                x_inc, y_inc = x_inc + 1, y_inc + 1
    return count


def deduplicate_squares(squares: list[Square]) -> list[Square]:
    seen: set[frozenset[Position]] = set()
    result: list[Square] = []

    for square in squares:
        key = frozenset(square)

        if key not in seen:
            seen.add(key)
            result.append(square)

    return result


def second(forest: Forest) -> int:
    rows_count = len(forest)

    def tree(x: int, y: int) -> bool:
        return 0 <= x < rows_count and 0 <= y < len(forest[x]) and forest[x][y]

    count = 0
    for x in range(rows_count):
        for y in range(len(forest[x])):
            if not forest[x][y]:
                continue
            inc = 1
            while x + inc < rows_count and y + inc < len(forest[x + inc]):
                for rot in range(-inc + 1, inc + 1):
                    if (
                        tree(x + rot, y + inc)
                        and tree(x + inc, y - rot)
                        and tree(x + inc + rot, y + inc - rot)
                    ):
                        count += 1
                inc += 1
    return count


with open("./input.txt") as file:
    forest: Forest = [
        [cell == "#" for cell in line.strip()] for line in file.readlines()
    ]

    print(first(forest))
    print(second(forest))
