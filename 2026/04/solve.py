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


def calc_smallest_code_rec(pattern, code, next_options, color_options):
    if len(next_options) == 0:
        return len(code) + 1

    pattern_options = [pattern + c for c in color_options] if next_options[0] == '?' else [pattern + next_options[0]]
    for p in pattern_options:
        if matches_code(p, code):
            return len(p)

    return min([calc_smallest_code_rec(p, code, next_options[1:], color_options) for p in pattern_options])



def calc_smallest_code(code):
    color_options = set(code) - {'?'}
    pattern = ''
    if len(color_options) <= 1:
        return 1
    else:
        return calc_smallest_code_rec(pattern, code, code, color_options)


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
    assert part2(test_1.splitlines()) == 16

    with open('input') as f:
        data = f.read()

    print(part1(data.splitlines()))
    print(part2(data.splitlines()))

