#!/usr/bin/env python
from collections import Counter

test_1 = """obbvb"""
test_2 = """vbgyor"""
test_3 = """rybryb"""
test_4 = """roygbvroygbvroygbv"""

waypoints = "roygbv"


def get_waypoint_steps():
    steps = dict()

    for i, w in enumerate(waypoints):
        my_steps = waypoints[i:] + waypoints[0:i]
        for j, e in enumerate(my_steps):
            steps[(w, e)] = len(waypoints) if w == e else j

    return steps


def parse_data(data):
    return [c for c in data[0]]


def part1(data):
    parsed = parse_data(data)
    all_steps = ['r'] + parsed
    waypoint_steps = get_waypoint_steps()

    return sum([waypoint_steps[s] for s in zip(all_steps, all_steps[1:])])


def part2(data):
    parsed = parse_data(data)
    all_steps = ['r'] + parsed
    counts = Counter(all_steps)
    waypoint_steps = get_waypoint_steps()

    cur_pos = 'r'
    possible_pos = counts.keys()
    total_steps = 0

    while possible_pos:
        if cur_pos in possible_pos:
            total_steps += (counts[cur_pos] - 1) * len(waypoints)
            possible_pos = [p for p in possible_pos if p != cur_pos]
        else:
            max_next_step = sorted(possible_pos, key=lambda p: -waypoint_steps[(cur_pos, p)])[0]
            total_steps += waypoint_steps[(cur_pos, max_next_step)]
            cur_pos = max_next_step

    return total_steps


if __name__ == '__main__':

    assert part1(test_1.splitlines()) == 16
    assert part1(test_2.splitlines()) == 30
    assert part2(test_3.splitlines()) == 32
    assert part2(test_4.splitlines()) == 103

    with open('input') as f:
        data = f.read()

    print(part1(data.splitlines()))
    print(part2(data.splitlines()))

