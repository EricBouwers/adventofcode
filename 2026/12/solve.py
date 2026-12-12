#!/usr/bin/env python
import heapq
from collections import defaultdict
from heapq import heapify
from functools import cache
from math import inf

test_1 = """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##"""
test_2 = """"""


STEPS = [(0,1), (0,-1), (1,0), (-1,0)]

def new_positions(p, grid):
    return [
        (p[0] + s[0], p[1] + s[1]) for s in STEPS if (p[0] + s[0], p[1] + s[1]) in grid.keys()
    ]


def parse_data(data):
    rooms = {}
    name, recurse, mundane = None, None, None
    to_fill, y = None, 0

    for d in data:
        if "Room" in d:
            if name is not None:
                rooms[name] = (recurse, mundane)

            name = d.split(" ")[1][1]
            recurse, mundane, to_fill, y = None, None, None, None
        elif not d:
            if recurse is None:
                recurse = {}
                to_fill = recurse
                y = 0
            elif mundane is None:
                mundane = {}
                to_fill = mundane
                y = 0
        else:
            for x, c in enumerate(d):
                if c != "#":
                    to_fill[(x, y)] = c
            size = len(d)
            y += 1

    rooms[name] = (recurse, mundane)
    return rooms, size


def print_grid(board):
    max_x = max([k[0] for k in board.keys()]) + 1
    max_y = max([k[1] for k in board.keys()]) + 1
    for y in range(0, max_y):
        print(''.join([board[(x, y)] if (x,y) in board else '#' for x in range(0, max_x)]))


def find_minimal_path(p1, p2, room):
    states = [(0, p1)]
    heapify(states)
    seen_pos = {}

    while states:
        steps, cur_pos = heapq.heappop(states)
        if cur_pos == p2:
            return steps
        else:
            steps += 1
            for new_pos in new_positions(cur_pos, room):
                if new_pos not in seen_pos or seen_pos[new_pos] > steps:
                    seen_pos[new_pos] = steps
                    heapq.heappush(states, (steps, new_pos))


def find_minimal_path_nodes(p1, p2, room):
    states = [(0, p1)]
    heapify(states)
    seen_pos = {}

    while states:
        steps, cur_pos = heapq.heappop(states)
        if cur_pos == p2:
            return steps
        else:
            for new_pos, d in room[cur_pos]:
                cur_cost = steps + d
                if new_pos not in seen_pos or seen_pos[new_pos] > cur_cost:
                    seen_pos[new_pos] = cur_cost
                    heapq.heappush(states, (cur_cost, new_pos))


ROOMS = None

@cache
def find_minimal_recursive_paths(recurse, r, size):
    if recurse == 0:
        room = ROOMS[r][1]
        points = [p for p in room.keys() if p[0] in [0, size-1] or p[1] in [0, size-1]]
        dists = {(p1, p2): find_minimal_path(p1, p2, room) for p2 in points for p1 in points if p1 != p2}
        result = defaultdict(list)
        for k, v in [(k, v) for k,v in dists.items() if v is not None]:
            result[k[0]].append((k[1], v))

        return result
    else:
        room = ROOMS[r][0]
        level_size = size**recurse
        graph = defaultdict(list)

        for x in range(size):
            for y in range(size):
                offset = (level_size * x, level_size * y)
                sub_dists = find_minimal_recursive_paths(recurse - 1, room[(x,y)], size)
                for sub_x, sub_ys in sub_dists.items():
                    for sub_y, dist in sub_ys:
                        graph[((offset[0] + sub_x[0], offset[1] + sub_x[1]))].append(((offset[0] + sub_y[0], offset[1] + sub_y[1]), dist))

        for p in graph:
            graph[p] += [(new_pos, 1) for new_pos in new_positions(p, graph)]

        points = [p for p in graph.keys() if p[0] in [0, size*level_size-1] or p[1] in [0, size*level_size-1]]
        dists = {(p1, p2): find_minimal_path_nodes(p1, p2, graph) for p2 in points for p1 in points if p1 != p2}
        result = defaultdict(list)
        for k, v in [(k, v) for k,v in dists.items() if v is not None]:
            result[k[0]].append((k[1], v))
        return result



def part1(data, recurse=9):
    global ROOMS
    ROOMS, size = parse_data(data)

    for r in ROOMS:
        find_minimal_recursive_paths(0, r, size)

    min_found = inf
    all_dists = find_minimal_recursive_paths(recurse, 'T', size)
    max_y = size ** (recurse + 1) - 1
    for s, ends in all_dists.items():
        for e, dist in ends:
            if s[0] == 0 and e[0] == max_y:
                min_found = min(dist, min_found)

    return min_found


def part2(data):
    parsed = parse_data(data)
    return None


if __name__ == '__main__':

    assert part1(test_1.splitlines(), recurse=0) == 6
    assert part1(test_1.splitlines(), recurse=1) == 40
    assert part1(test_1.splitlines()) == 19472200
    assert part2(test_1.splitlines()) == None

    with open('input') as f:
        data = f.read()

    print(part1(data.splitlines()))
    print(part2(data.splitlines()))

