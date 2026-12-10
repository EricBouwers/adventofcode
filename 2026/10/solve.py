#!/usr/bin/env python
from heapq import heapify, heappop, heappush

test_1 = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""
test_2 = """"""


def parse_data(data):
    regions = []
    region, robots, shelters, y = {}, [], [], 0
    for d in data:
        if d:
            for x, c in enumerate(d):
                if c == "@":
                    robots.append((x,y))
                elif c == "S":
                    shelters.append((x,y))
                elif c == " ":
                    c = "#"
                region[(x,y)] = c
            y += 1
        else:
            regions.append((robots, shelters, region))
            region, robots, shelters, y = {}, [], [], 0

    regions.append((robots, shelters, region))

    return regions


def print_region(region):
    max_x = max([k[0] for k in region.keys()]) + 1
    max_y = max([k[1] for k in region.keys()]) + 1
    for y in range(0, max_y):
        print(''.join([region[(x, y)] for x in range(0, max_x)]))


def add_step(c1, c2):
    return c1[0] + c2[0], c1[1] + c2[1]


def find_shelter_per_robot(robot_pos, shelters, region):
    states = [(0, robot_pos, None)]
    heapify(states)

    while states:
        steps, cur_pos, prev_pos = heappop(states)
        steps += 1
        for s in [(0,1),(1,0),(0,-1),(-1,0)]:
            new_pos = add_step(cur_pos, s)
            if new_pos in shelters:
                return steps
            else:
                if region[new_pos] != "#" and new_pos != prev_pos:
                    heappush(states, (steps, new_pos, cur_pos))


def find_shelter_for_all_robots(robots, shelters, region):
    cur_dist = sum([find_shelter_per_robot(r, shelters, region) for r in robots])
    states = [(cur_dist, 0, robots, [None]*len(robots))]
    heapify(states)
    seen_robot_states = {tuple(robots): cur_dist}
    cur_min = len(region)

    while states:
        dist, steps, cur_pos, prev_pos = heappop(states)
        steps += 1
        print(dist, steps)

        for s in [(0,1),(1,0),(0,-1),(-1,0)]:
            new_pos = [add_step(p, s) for p in cur_pos]
            new_pos = [p_old if region[p_new] == "#" else p_new for p_new, p_old in zip(new_pos, cur_pos)]

            if all([np in shelters for np in new_pos]):
                cur_min = min(steps, cur_min)
                states = [s for s in states if s[1] < cur_min]
            else:
                state_key = tuple(new_pos)
                cur_dist = sum([find_shelter_per_robot(r, shelters, region) for r in new_pos])
                better = seen_robot_states.get(state_key, len(region.keys())) > steps
                if new_pos != prev_pos and better and steps < cur_min:
                    seen_robot_states[state_key] = steps
                    heappush(states, (cur_dist, steps, new_pos, cur_pos))

    return cur_min


def part1(data):
    regions = parse_data(data)

    total = 1
    for robots, shelters, region in regions:
        region_total = 0
        for robot in robots:
            steps = find_shelter_per_robot(robot, shelters, region)
            region_total += steps
        total *= region_total

    return total


def part2(data):
    regions = parse_data(data)

    total = 1
    # for robots, shelters, region in regions:
    #     steps = find_shelter_for_all_robots(robots, shelters, region)
    #     total *= steps
    #     print(total)

    robots, shelters, region = regions[0]
    steps = find_shelter_for_all_robots(robots, shelters, region)
    print("steps")

    return total


if __name__ == '__main__':

    assert part1(test_1.splitlines()) == 48384
    assert part2(test_1.splitlines()) == 21*16*34

    with open('input') as f:
        data = f.read()

    print(part1(data.splitlines()))
    print(part2(data.splitlines()))

