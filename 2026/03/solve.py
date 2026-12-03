#!/usr/bin/env python

test_1 = """#.###
.##.#
##.##
.#.#.
.##.#"""
test_2 = """.##..
.##.#
.....
#.##.
..##."""
test_3 = """#.#.#
.....
#.#.#
.....
#.#.#"""
test_4 = """#####
#####
#####
#####
#####"""
test_5 = """..#..
.....
#...#
.....
..#.."""
test_6 = """.#...
....#
.....
#....
...#."""


def parse_data(data):
    return [
        (x, y) for y, r in enumerate(data) for x, c in enumerate(r) if c == "#"
    ]



def part1(data):
    trees = parse_data(data)
    tree_set = set(trees)

    squares = 0

    while trees:
        me = trees.pop(0)
        cur_row = [other for other in trees if me[1] == other[1] and me != other]
        for other in cur_row:
            cur_dist = other[0] - me[0]
            left_corner = (me[0], me[1] + cur_dist) in tree_set
            right_corner = (other[0], other[1] + cur_dist) in tree_set
            if left_corner and right_corner:
                squares += 1


    return squares



def part2(data):
    trees = parse_data(data)
    tree_set = set(trees)
    squares = 0

    while trees:
        me = trees.pop(0)
        cur_row = [other for other in trees if (me[1] == other[1] or me[0] < other[0]) and me != other]
        for other in cur_row:
            cur_x_dist = other[0] - me[0]
            cur_y_dist = other[1] - me[1]
            left_corner = (me[0] - cur_y_dist, me[1] + cur_x_dist) in tree_set
            right_corner = (other[0] - cur_y_dist, other[1] + cur_x_dist) in tree_set
            if left_corner and right_corner:
                squares += 1

    return squares


if __name__ == '__main__':

    assert part1(test_1.splitlines()) == 1
    assert part1(test_2.splitlines()) == 2
    assert part1(test_3.splitlines()) == 5
    assert part1(test_4.splitlines()) == 30
    # assert part2(test_5.splitlines()) == 1
    # assert part2(test_6.splitlines()) == 1
    # assert part2(test_4.splitlines()) == 196

    with open('input') as f:
        data = f.read()

    print(part1(data.splitlines()))
    print(part2(data.splitlines()))

