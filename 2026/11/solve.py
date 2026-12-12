#!/usr/bin/env python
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


def reverse_conditional_add(x, i, j, op):
    result = []

    start_from_range = min((x[0] - i), (x[1] - i))
    end_from_range = max((x[0] - i), (x[1] - i))

    if op == lt:
        if  end_from_range < j:
            result.append((start_from_range, end_from_range))
        if x[0] >= j:
            result.append((x[0], x[1]))
        if start_from_range < j < end_from_range:
            result.append((start_from_range, j - 1))
            result.append((j + i - 1, x[1]))
    else:
        if x[1] <= j:
            result.append((x[0], x[1]))
        if start_from_range > j:
            result.append((start_from_range, end_from_range))
        if start_from_range < j <= end_from_range:
            result.append((x[0], end_from_range))

    return result



def reverse_conditional_sub(x, i, j, op):
    result = []

    start_from_range = min((i - x[0]), (i - x[1]))
    end_from_range =  max((i - x[0]), (i - x[1]))

    if op == lt:
        if  end_from_range < j:
            result.append((start_from_range, end_from_range))
        if x[0] >= j:
            result.append((x[0], x[1]))
        if start_from_range < j < end_from_range:
            result.append((x[0], end_from_range))
    else:
        if x[1] <= j:
            result.append((x[0], x[1]))
        if start_from_range > j:
            result.append((start_from_range, end_from_range))
        if start_from_range < j <= end_from_range:
            raise Exception("as")
            # result.append((start_from_range, j))
            # result.append((j + i - 1, x[1]))

    return result


def create_reverse_add(i, j, op):
    if op is not None:
        return lambda x: reverse_conditional_add(x, i, j, op)
    else:
        return lambda x: [(x[0] - i, x[1] - i)]


def create_reverse_sub(i, j, op):
    if op is not None:
        return lambda x: reverse_conditional_sub(x, i, j, op)
    else:
        return lambda x: [(i - x[0], i - x[1])]


def create_add_for_range(i, j, op):
    if op is not None:
        return lambda x:  range_conditional_add(x, i, j, op)
    else:
        return lambda x: [((x + i), (x + i))]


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


def reverse_parse_data(data):
    statements = []
    for d in data:
        op, j = None, None
        parts = d.split(" ")
        if "if" in d:
            op = lt if "<" in d else gt
            j = int(parts[-1])

        if "+" in d:
            statements.append(create_reverse_add(int(parts[4]), j, op))
        elif '-' in d:
            statements.append(create_reverse_sub(int(parts[2]), j, op))


    return statements[::-1]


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
    rev_statements = reverse_parse_data(data)
    statements = parse_data(data)
    range_statemenges = parse_data_for_ranges(data)

    acc = {(-inf,inf)}

    for i, s in enumerate(rev_statements):
        new_acc = set()
        for a in acc:
            new_acc.update(s(a))
        acc = set(merge_ranges(new_acc))
        # numbers = sorted(set([x for f,t in acc for x in range(f,t+1) ]))
        # print(i, len(numbers), numbers)
        print(i, len(acc))

    total = 0
    for r1, r2 in acc:
        total += (r2 - r1) + 1

    print(total)

    return total



if __name__ == '__main__':

    assert part1(test_1.splitlines()) == 3545
    assert part2(test_1.splitlines()) == 40

    with open('input') as f:
        data = f.read()

    print(part1(data.splitlines()))
    # print(part2(data.splitlines()))

