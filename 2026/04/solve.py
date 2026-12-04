#!/usr/bin/env python

test_1 = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""
test_2 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""


def parse_data(data):
    return data


def matches_code(pattern, code):
    if not code:
        return True
    else:
        match_char = code[0] == '?' or pattern[0] == code[0]
        return match_char and matches_code(pattern[1:] + pattern[0], code[1:])


def minimal_length_needed(pattern, code):
    len_code = len(code)
    len_pattern = len(pattern)
    for i in range(len_pattern, len_code):
        matches = True
        cur_j = 0
        while matches and cur_j < len_code:
            matches = matches_code(pattern, code[cur_j: cur_j + len_pattern])
            cur_j += i

        if cur_j > len_code:
            return i

    return len(code)


def calc_smallest_code(code):
    color_options = set(code) - {'?'}
    if len(color_options) <= 1:
        return 1

    pattern_options = [(c, minimal_length_needed(c, code)) for c in color_options if matches_code(c, code[0])]
    smallest_seen = len(code)
    iterations = 25

    while pattern_options:
        pattern, minimal_size_needed = pattern_options.pop(0)

        if matches_code(pattern, code):
            return len(pattern)
        elif iterations == 0:
            return smallest_seen
        else:
            if minimal_size_needed == smallest_seen:
                iterations -= 1
            else:
                smallest_seen = minimal_size_needed
                iterations = 25

            next_char = code[len(pattern)]
            if next_char == "?":
                pattern_options += [(pattern + c, minimal_length_needed(pattern + c, code)) for c in color_options if matches_code(pattern + c, code[0:len(pattern) + 1])]
            else:
                pattern_options.append((pattern + next_char, minimal_length_needed(pattern + next_char, code)))

            pattern_options.sort(key=lambda x: x[1])


def part1(data):
    codes = parse_data(data)
    return sum([calc_smallest_code(c) for c in codes])


def part2(data):
    parsed = parse_data(data)
    complete_barcode = "".join(parsed)
    return calc_smallest_code(complete_barcode)


if __name__ == '__main__':

    assert matches_code("rgb", "rgbrgbrgbr")
    assert matches_code("vr", "?rv")
    assert matches_code("ovyvo", "o??v???y")
    assert matches_code("rrovbrgogryybvro", "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r")
    assert part1(test_1.splitlines()) == 16
    assert part2(test_2.splitlines()) == 16

    with open('input') as f:
        data = f.read()

    print(part1(data.splitlines()))
    print(part2(data.splitlines()))

