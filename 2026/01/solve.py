#!/usr/bin/env python
from collections import Counter
from functools import reduce
from operator import mul

test_1 = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""
test_2 = """"""


def parse_data(data):
    return [int(d) for d in data]


def part1(data):
    parsed = parse_data(data)
    counter = Counter(parsed)
    most_common = counter.most_common(3)

    return reduce(mul,[x for x,y in most_common])


def part2(data):
    parsed = parse_data(data)
    counter = Counter(parsed)
    least_common = sorted(counter.items(), key=lambda t: t[1])[0:3]

    return reduce(mul,[x for x,y in least_common])


if __name__ == '__main__':

    assert part1(test_1.splitlines()) == 186276
    assert part2(test_1.splitlines()) == 193050

    with open('input') as f:
        data = f.read()

    print(part1(data.splitlines()))
    print(part2(data.splitlines()))

