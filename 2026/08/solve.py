#!/usr/bin/env python

test_1 = """Seed: abcde
Password start: 60
Password length: 8"""
test_2 = """"""


def parse_data(data):
    seed = data[0].split(" ")[-1]
    start = int(data[1].split(" ")[-1])
    length = int(data[2].split(" ")[-1])

    return seed, start, length


def find_password_naive(seed, start, length):
    password = seed
    cur_i = 1

    while len(password) < (start + length):
        i_pos = cur_i - 1
        to_pos = i_pos + cur_i
        password += password[i_pos:to_pos][::-1]
        cur_i += 1

    return password[start-1:start+length-1]


def find_password_calculations(seed, start, length):
    password = ""
    for i in range(start, start + length):
        while i > len(seed):
            offset = i - len(seed)
            step = int((offset * 2) ** (1/2))
            while step * (step+1) // 2 < offset:
                step += 1
            t_i = step * (step+1) // 2
            i = step + (t_i - offset)

        password += seed[i - 1]

    return password


def part1(data):
    seed, start, length = parse_data(data)
    return find_password_naive(seed, start, length)


def part2(data):
    seed, start, length = parse_data(data)
    new_start = 100000000000000 + start
    return find_password_calculations(seed, new_start, length)


if __name__ == '__main__':

    assert part1(test_1.splitlines()) == "dceacbed"
    assert part2(test_1.splitlines()) == "edebcaac"

    with open('input') as f:
        data = f.read()

    print(part1(data.splitlines()))
    print(part2(data.splitlines()))

