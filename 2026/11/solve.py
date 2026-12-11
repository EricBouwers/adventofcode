#!/usr/bin/env python
from operator import lt, gt

test_1 = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""
test_2 = """"""


def create_add(i, j, op):
    if op is not None:
        return lambda x: x + i if op(x, j) else x
    else:
        return lambda x: x + i


def create_sub(i, j, op):
    if op is not None:
        return lambda x: i - x if op(x, j) else x
    else:
        return lambda x: i - x


def parse_data(data):
    statements = []
    for d in data:
        op, j = None, None
        parts = d.split(" ")
        if "if" in d:
            op = lt if "<" in d else gt
            j = int(parts[-1])

        if "+" in d:
            statements.append(create_add(int(parts[4]), j, op))
        elif '-' in d:
            statements.append(create_sub(int(parts[2]), j, op))


    return statements


def part1(data):
    statements = parse_data(data)

    acc = 2026
    for s in statements:
        acc = s(acc)

    return acc


def part2(data):
    statements = parse_data(data)
    to_find = 2026
    return None


if __name__ == '__main__':

    assert part1(test_1.splitlines()) == 3545
    assert part2(test_1.splitlines()) == 40

    with open('input') as f:
        data = f.read()

    print(part1(data.splitlines()))
    print(part2(data.splitlines()))

