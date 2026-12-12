#!/usr/bin/env python
from collections import defaultdict
from math import inf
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


def range_add(x, i, j, op):
    result = defaultdict(lambda: 0)

    if op is None:
        do_apply = x
        dont_apply = dict()
    else:
        do_apply, dont_apply = defaultdict(lambda:0), defaultdict(lambda:0)

        for (start, end), c in x.items():
            if op == lt:
                if start >= j:
                    dont_apply[(start, end)] += c
                elif end < j:
                    do_apply[(start, end)] += c
                else:
                    do_apply[(start, j - 1)] += c
                    dont_apply[(j, end)] += c
            else:
                if end <= j:
                    dont_apply[(start, end)] += c
                elif start > j:
                    do_apply[(start, end)] += c
                else:
                    dont_apply[(start, j)] += c
                    do_apply[(j + 1, end)] += c

    for (s, e), c in do_apply.items():
        result[(s + i, e + i)] = c

    for (s, e), c in dont_apply.items():
        result[(s, e)] += c

    return result


def range_sub(x, i, j, op):
    result = defaultdict(lambda: 0)

    if op is None:
        do_apply = x
        dont_apply = dict()
    else:
        do_apply, dont_apply = defaultdict(lambda: 0), defaultdict(lambda: 0)

        for (start, end), c in x.items():
            if op == lt:
                if start >= j:
                    dont_apply[(start, end)] += c
                elif end < j:
                    do_apply[(start, end)] += c
                else:
                    do_apply[(start, j - 1)] += c
                    dont_apply[(j, end)] += c
            else:
                if end <= j:
                    dont_apply[(start, end)] += c
                elif start > j:
                    do_apply[(start, end)] += c
                else:
                    dont_apply[(start, j)] += c
                    do_apply[(j + 1, end)] += c

    for (s, e), c in do_apply.items():
        result[(i - e, i - s)] += c

    for (s, e), c in dont_apply.items():
        result[(s, e)] += c

    return result

def create_add_for_range(i, j, op):
    return lambda x:  range_add(x, i, j, op)


def create_sub_for_range(i, j, op):
    return lambda x:  range_sub(x, i, j, op)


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

def parse_data_for_ranges(data):
    statements = []
    for d in data:
        op, j = None, None
        parts = d.split(" ")
        if "if" in d:
            op = lt if "<" in d else gt
            j = int(parts[-1])

        if "+" in d:
            statements.append(create_add_for_range(int(parts[4]), j, op))
        elif '-' in d:
            statements.append(create_sub_for_range(int(parts[2]), j, op))


    return statements


def find_location_id(id, statements):
    acc = id
    for s in statements:
        acc = s(acc)

    return acc


def merge_ranges(all_ranges):
    if not all_ranges:
        return all_ranges

    all_ranges = sorted([tuple(sorted(a)) for a in all_ranges])
    prev_range = all_ranges[0]
    new_ranges = []
    for cur_range in all_ranges[1:]:
        if prev_range[1] >= cur_range[0] or prev_range[1] == (cur_range[0] - 1):
            prev_range = (prev_range[0], cur_range[1])
        else:
            new_ranges.append(prev_range)
            prev_range = cur_range

    new_ranges.append(prev_range)

    return new_ranges

def part1(data):
    statements = parse_data(data)
    return find_location_id(2026, statements)


def part2(data):
    range_statements = parse_data_for_ranges(data)

    acc = defaultdict(lambda: 0)
    acc[(-inf, inf)] = 1

    for i, s in enumerate(range_statements):
        acc = s(acc)

    total = 0
    for (r1, r2), c in acc.items():
        if r1 <= 2026 <= r2:
            total += c

    return total


if __name__ == '__main__':

    assert part1(test_1.splitlines()) == 3545
    assert part2(test_1.splitlines()) == 40

    with open('input') as f:
        data = f.read()

    print(part1(data.splitlines()))
    print(part2(data.splitlines()))

