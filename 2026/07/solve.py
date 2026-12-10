#!/usr/bin/env python
from collections import defaultdict

from z3 import Real, z3

test_1 = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""
test_2 = """"""


def create_add(to_add):
    return lambda x: (x[0] + to_add[0], x[1] + to_add[1])


def calc_between(x, y):
    return x[0] + int((y[0] - x[0]) / 2), x[1] + int((y[1] - x[1]) / 2)


def calc_from(x, y):
    return x[0] + 2 * y[0], x[1] + 2 * y[1]


def calc_to(x, y):
    return x[0] - 2 * y[0], x[1] - 2 * y[1]


def parse_data(data):
    knowns, calculations, betweens = {}, defaultdict(list), defaultdict(list)
    for d in data:
        if " is at " in d:
            parts = d.split(" is at ")
            knowns[parts[0]] = tuple([int(x) for x in parts[1].split(",")])
        elif " from " in d:
            parts = d.split(" ")
            to_add = tuple([int(x) for x in parts[2].split(",")])
            to_sub = (-to_add[0], -to_add[1])
            calculations[parts[0]].append((create_add(to_add), [parts[-1]]))
            calculations[parts[-1]].append((create_add(to_sub), [parts[0]]))

        elif " between " in d:
            parts = d.split(" ")
            a = parts[0]
            b = parts[3]
            c = parts[5]
            deps = tuple(sorted([b, c]))

            for _, other_deps in calculations[a]:
                if len(other_deps) == 2:
                    (b1, c1) = other_deps
                    if b1 == b:
                        calculations[c1].append((lambda x: x, [c]))
                        calculations[c].append((lambda x: x, [c1]))
                    elif c1 == c:
                        calculations[b].append((lambda x: x, [b1]))
                        calculations[b1].append((lambda x: x, [b]))

            calculations[a].append((calc_between, [b, c]))
            calculations[b].append((calc_from, [c, a]))
            calculations[c].append((calc_to, [b, a]))

            if deps in betweens:
                for dep in betweens[deps]:
                    calculations[a].append((lambda x: x, [dep]))
                    calculations[dep].append((lambda x: x, [a]))

            betweens[deps].append(a)

        else:
            raise Exception("unsupported statement!")

    return knowns, calculations


def find_unknown(find, knowns, calculations):
    states = [[find]]

    while states:
        unknowns = states.pop()
        unknown = unknowns.pop()

        possible_calculations = calculations[unknown]
        possible_calculations = [(c, deps) for c,deps in possible_calculations if all([d not in unknowns for d in deps])]
        possible_calculations = [(c, deps) for c,deps in possible_calculations if all([d in knowns or d in calculations for d in deps])]

        for calc, depends in possible_calculations:
            unknown_deps = [d for d in depends if d not in knowns]
            if unknown_deps:
                new_unknown = [u for u in unknowns]
                new_unknown.append(unknown)
                new_unknown += unknown_deps
                states.append(new_unknown)
            else:
                params = [knowns[d] for d in depends]
                value = calc(*params)
                knowns[unknown] = value

                if unknowns:
                    states.append(unknowns)


    return knowns[find]


def find_unknown_z3(data, to_find):
    create_symbols = lambda x: (Real(f"{x}_x"), Real(f"{x}_y"))
    symbols = {}
    solver = z3.Solver()

    for d in data:
        if " is at " in d:
            parts = d.split(" is at ")
            r_x, r_y = symbols.get(parts[0], create_symbols(parts[0]))
            values = [int(x) for x in parts[1].split(",")]

            solver.add(r_x == values[0])
            solver.add(r_y == values[1])

        elif " from " in d:
            parts = d.split(" ")
            to_add = tuple([int(x) for x in parts[2].split(",")])
            f_x, f_y = symbols.get(parts[0], create_symbols(parts[0]))
            t_x, t_y = symbols.get(parts[-1], create_symbols(parts[-1]))

            solver.add(f_x == (t_x + to_add[0]))
            solver.add(f_y == (t_y + to_add[1]))

        elif " between " in d:
            parts = d.split(" ")
            a = parts[0]
            b = parts[3]
            c = parts[5]

            a_x, a_y = symbols.get(a, create_symbols(a))
            b_x, b_y = symbols.get(b, create_symbols(b))
            c_x, c_y = symbols.get(c, create_symbols(c))

            solver.add(c_x == b_x + 2 * (a_x - b_x))
            solver.add(c_y == b_y + 2 * (a_y - b_y))

        else:
            raise Exception("unsupported statement!")

    assert solver.check() == z3.sat
    model = solver.model()

    f_x, f_y = symbols.get(to_find, create_symbols(to_find))
    return model.evaluate(f_x), model.evaluate(f_y)


def part1(data, find="SHOVEL"):
    knowns, calculations = parse_data(data)

    naive = find_unknown(find, knowns, calculations)
    with_z3 = find_unknown_z3(data, find)

    assert naive == with_z3
    return naive


def part2(data):
    return find_unknown_z3(data, 'X')



if __name__ == '__main__':

    assert calc_between((10623,13546), (10379,13888)) == (10501,13717)
    assert part1(test_1.splitlines()) == (10185,13797)

    with open('input') as f:
        data = f.read()

    print(part1(data.splitlines()))
    print(part2(data.splitlines()))

