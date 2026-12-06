#!/usr/bin/env python
from collections import defaultdict

test_1 = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""
test_2 = """"""


def parse_data(data):
    connections = defaultdict(set)
    for l in data:
        parts = l.split("-")
        f = int(parts[0])
        to = [int(x) for x in parts[1].split(',')]
        for t in to:
            connections[f].add(t)
            connections[t].add(f)
    return connections


def print_dot(parsed):
    with open('graph.dot', 'w') as f:
        print("strict graph {", file=f)
        for fn in parsed.keys():
            for tn in parsed[fn]:
                print(f"{fn}-- {tn}", file=f)
        print("}", file=f)


def print_grid(grid, size):
    for y in range(0, size):
        print(" ".join([str(grid[(x,y)]) for x in range(0, size)]))


def graph_to_grid(nodes, tl_corner, neighbour):
    grid = {}
    grid[(0, 0)] = tl_corner
    grid[(1, 0)] = neighbour

    nodes_to_place = nodes.keys() - {tl_corner} - {grid[(1, 0)]}
    cur_x = 2
    cur_y = 0
    hit_edge = False
    edge_size = len(nodes)
    while nodes_to_place:

        if cur_x == 0:
            new_node = (nodes[grid[(0, cur_y - 1)]] - set(grid.values())).pop()
            hit_edge = False
        elif cur_y == 0:
            node_options = nodes[grid[(cur_x - 1, cur_y)]] - set(grid.values())
            new_node = sorted(list(node_options), key=lambda x: len(nodes[x]))[0]
            hit_edge = len(nodes[new_node]) == 2
        else:
            left_nodes = nodes[grid[(cur_x - 1, cur_y)]]
            top_nodes = nodes[grid[(cur_x, cur_y - 1)]]
            new_node = (left_nodes.intersection(top_nodes) - set(grid.values())).pop()

            hit_edge = len(nodes[new_node]) == (2 if cur_y == edge_size else 3)

        grid[(cur_x, cur_y)] = new_node
        nodes_to_place.remove(new_node)

        if hit_edge:
            edge_size = min(edge_size, cur_x)
            cur_y += 1
            cur_x = 0
        else:
            cur_x += 1

    return grid, edge_size + 1


def part1(data):
    nodes = parse_data(data)
    corners = [k for k,v in nodes.items() if len(v) == 2]
    grid, edge_size = graph_to_grid(nodes, corners[0], nodes[corners[0]].pop())

    return grid[(int(edge_size / 2), int(edge_size / 2))]


def find_coordinate(grid, value):
    for k, v in grid.items():
        if v == value:
            return k
    return None


def part2(data):
    nodes = parse_data(data)
    corners = [k for k,v in nodes.items() if len(v) == 2]
    x, y = 0, 1
    found_grid = False

    rotations = [(c, n) for c in corners for n in nodes[c]]

    while rotations and not found_grid:
        c, n = rotations.pop()
        grid, edge_size = graph_to_grid(nodes, c, n)

        cor_1 = find_coordinate(grid, 1)
        cor_2 = find_coordinate(grid, 2)
        cor_3 = find_coordinate(grid, 3)

        if all([
            cor_1[x] - cor_2[x] == 18,
            cor_1[y] - cor_2[y] == -29,
            cor_2[x] - cor_3[x] == -27,
            cor_2[y] - cor_3[y] == 24,
            cor_1[x] - cor_3[x] == -9,
            cor_1[y] - cor_3[y] == -5,
            ]):
            found_grid = True

    if found_grid:
        needed_1 = (47,30)
        to_translate_x = needed_1[x] - cor_1[x]
        to_translate_y = needed_1[y] - cor_1[y]

        cor_2026 = find_coordinate(grid, 2026)
        print(cor_2026, to_translate_x, to_translate_y)
        return cor_2026[x] + to_translate_x, cor_2026[y] + to_translate_y

    return None


if __name__ == '__main__':

    assert part1(test_1.splitlines()) == 6

    with open('input') as f:
        data = f.read()

    print(part1(data.splitlines()))
    print(part2(data.splitlines()))

