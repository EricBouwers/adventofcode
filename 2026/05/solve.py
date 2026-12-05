#!/usr/bin/env python

test_1 = """[9] [*9] [/2] [1->9] [oct] [bksp]"""
test_2 = """"""


def parse_data(data):
    operations = {}
    for b in data[0].replace("[","").replace("]","").split(" "):
        if b.isdigit():
            operations[b] = lambda x, p: int(p) if x == 0 else int(str(x) + p)
        elif b[0] == '*':
            operations[b] = lambda x, p: x * int(p[1:])
        elif b[0] == '/':
            operations[b] = lambda x, p: int(x / int(p[1:]))
        elif b[1] == '-':
            operations[b] = lambda x, p: int(str(x).replace(p[0], p[-1]))
        elif b == 'oct':
            operations[b] = lambda x, _: int(oct(x)[2:])
        elif b == 'bksp':
            operations[b] = lambda x, _: int(str(x)[0:-1] if len(str(x)) > 1 else 0)

    return operations


def calc_result(program, press_implementations, start_num=0):
    result = start_num
    for p in program:
        new_result = press_implementations[p](result, p)
        result = result if len(str(new_result)) > 4 else new_result

    return result


def part1(data):
    press_implementations = parse_data(data)
    end_numbers = {0}
    programs = [[p] for p in press_implementations.keys()]

    for i in range(0, 3):
        for program in programs:
            end_numbers.add(calc_result(program, press_implementations))
        programs = [ p1 + [p2] for p1 in programs for p2 in press_implementations.keys()]

    return sum(end_numbers)


def part2(data):
    press_implementations = parse_data(data)
    seen_numbers = set()
    numbers_to_check = [0]

    while numbers_to_check:
        cur_num = numbers_to_check.pop()
        for p in press_implementations.keys():
            result = calc_result([p], press_implementations, start_num=cur_num)
            if result not in seen_numbers:
                seen_numbers.add(result)
                numbers_to_check.append(result)


    return sum(seen_numbers)


if __name__ == '__main__':

    assert part1(test_1.splitlines()) == 4268
    assert part2(test_1.splitlines()) == 35332647

    with open('input') as f:
        data = f.read()

    print(part1(data.splitlines()))
    print(part2(data.splitlines()))

