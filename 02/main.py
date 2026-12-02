COLORS = "roygbv"


def dist(curr: int, next: int):
    return (next - curr - 1) % len(COLORS) + 1


def first(program: str):
    pos = 0
    total = 0
    for ch in program:
        c = COLORS.index(ch)
        total += dist(pos, c)
        pos = c
    print(total)


def second(program: str):
    counts = [program.count(c) for c in COLORS]
    pos = 0
    total = 0
    for _ in range(len(program)):
        best = max((c for c in range(6) if counts[c]), key=lambda c: dist(pos, c))
        total += dist(pos, best)
        counts[best] -= 1
        pos = best
    print(total)


with open("./input.txt") as file:
    program = file.readline()
    first(program)
    second(program)
