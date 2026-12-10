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
        print(''.join([str(region[(x, y)]) for x in range(0, max_x)]))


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


def calc_costs(shelters, region):
    costs = {s: 0 for s in shelters}
    queue = [s for s in shelters]
    while queue:
        p = queue.pop()
        for s in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            new_p = add_step(p, s)
            if new_p in region and new_p not in costs:
                costs[new_p] = costs[p] + 1
                queue.append(new_p)

    return costs


def find_shelter_for_all_robots(robots, shelters, region):
    allowed_places = set([k for k, v in region.items() if v != "#"])
    costs = calc_costs(shelters, allowed_places)

    my_costs = max([costs[r] for r in robots]) + 0
    states = [(my_costs, 0, robots)]
    heapify(states)

    seen_robot_states = {tuple(robots): 0}

    while states:
        to_go, steps, cur_pos = heappop(states)

        steps += 1

        for s in [(0,1),(1,0),(0,-1),(-1,0)]:
            new_pos = [add_step(p, s) for p in cur_pos]
            new_pos = tuple([p_new if p_new in allowed_places else p_old for p_new, p_old in zip(new_pos, cur_pos)])

            if all([np in shelters for np in new_pos]):
                return steps
            else:
                my_costs = max([costs[r] for r in new_pos]) + steps
                if steps < seen_robot_states.get(new_pos, steps+1):
                    seen_robot_states[new_pos] = steps
                    heappush(states, (my_costs, steps, new_pos))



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
    for robots, shelters, region in regions:
        steps = find_shelter_for_all_robots(robots, shelters, region)
        total *= steps
        print(total, steps)

    return total


if __name__ == '__main__':

    assert part1(test_1.splitlines()) == 48384
    assert part2(test_1.splitlines()) == 21*16*34

    with open('input') as f:
        data = f.read()

    print(part1(data.splitlines()))
    print(part2(data.splitlines()))

# 28 * 908280