COLORS = ["r", "o", "y", "g", "b", "v"]


def first(barcodes: list[str]):
    pass


def second(barcodes: list[str]):
    pass


with open("./input.txt") as file:
    barcodes = [line.strip() for line in file.readlines()]
    
    print(first(barcodes))
    print(second(barcodes))
