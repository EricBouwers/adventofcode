#!/usr/bin/env python

test_1 = """...#..
......
F...F.
L..7..
......
...#.."""
test_2 = """F-7
|#|
L-J"""
test_3 = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""

COSTS = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
MATCHES = {
    (True, True, False, False): 'L',
    (True, False, True, False): '|',
    (True, False, False, True): 'J',
    (False, True, True, False): 'F',
    (False, True, False, True): '-',
    (False, False, True, True): '7',
}
OPTIONS = {
    (True, True, True, False): ['L', '|', 'F'],
    (True, True, False, True): ['L', 'J', '-'],
    (True, False, True, True): ['|', 'J', '7'],
    (False, True, True, True): ['-', '7', 'F'],
    (True, True, True, True): ['-', '7', 'F', "|", "J", 'L'],
    (True, True, False, False): ['L'],
    (True, False, True, False): ['|'],
    (True, False, False, True): ['J'],
    (False, True, True, False): ['F'],
    (False, True, False, True): ['-'],
    (False, False, True, True): ['7'],
}
NOT_ALLOWED = {
    '|': [((1,0), ['7', 'J', '-']), ((-1,0), ['L', 'F', '-'])],
    '-': [((0,1), ['L', 'J', '|']), ((0,-1), ['7', 'F', '|'])],
    'F': [((-1,0), ['L', 'F', '-']), ((0,-1), ['7', 'F', '|'])],
    'J': [((1,0), ['7', 'J', '-']), ((0,1), ['L', 'J', '|'])],
    '7': [((1,0), ['7', 'J', '-']), ((0,-1), ['7', 'F', '|'])],
    'L': [((-1,0), ['L', 'F', '-']), ((0,1), ['L', 'J', '|'])],
}
STEPS = {
    '|': [(0,1),(0,-1)],
    '-': [(1,0),(-1,0)],
    'F': [(0,1),(1,0)],
    'J': [(0,-1),(-1,0)],
    '7': [(0,1),(-1,0)],
    'L': [(0,-1),(1,0)]
}
DIRECTION_OPTIONS = [
    ((0, -1), ['|', 'F', '7']),
    ((1, 0), ['-', '7', 'J']),
    ((0, 1), ['|', 'L', 'J']),
    ((-1, 0),['-', 'F', 'L'])
]


def parse_data(data):
    return {(x,y): c for y,l in enumerate(data) for x,c in enumerate(l) }


def add_diff(c1, c2):
    return c1[0] + c2[0], c1[1] + c2[1]


def get_match(board, k, diff, options, use_placeholder):
    return board.get(add_diff(k, diff)) in (options + ['.'] if use_placeholder else options)


def get_possible_match(board, k):
    return MATCHES.get(
        tuple([get_match(board, k, diff, options, True) for diff, options in DIRECTION_OPTIONS])
    )


def get_exact_match(board, k):
    return MATCHES.get(
        tuple([get_match(board, k, diff, options, False) for diff, options in DIRECTION_OPTIONS])
    )


def get_options(board, k):
    return [o for o in OPTIONS.get(
        tuple([get_match(board, k, diff, options, True) for diff, options in DIRECTION_OPTIONS])
    , ()) if is_possible(k, o, board)]


def trace_lines(board, allow_guesses):
    has_found_new_match = False
    for k in [k for k, v in board.items() if v == '.']:
        match = get_exact_match(board, k)

        if not match and allow_guesses:
            match = get_possible_match(board, k)

        if match:
            board[k] = match
            has_found_new_match = True

    return board, has_found_new_match


def calc_print_costs(board):
    return sum([COSTS.get(v, 0) * (1 + k[1] + 1000 * k[0]) for k, v in board.items()])


def print_board(board):
    max_x = max([k[0] for k in board.keys()]) + 1
    for y in range(0, max_x):
        print(''.join([board[(x, y)] for x in range(0, max_x)]))


def state_board(board):
    max_x = max([k[0] for k in board.keys()]) + 1
    return "".join([''.join([board[(x, y)] for y in range(0, max_x) for x in range(0, max_x)])])


def fill_in_empty_spots(board, allow_guesses=True):
    has_found_new = True
    while has_found_new:
        board, has_found_new = trace_lines(board, allow_guesses)

    return board


def is_possible(k, o, board):
    for diff, not_allowed in NOT_ALLOWED[o]:
        if board.get(add_diff(k, diff)) in not_allowed:
            return False

    return True


def take_step(cur_pos, o, seen_states):
    for s in STEPS.get(o):
        new_pos = add_diff(cur_pos, s)
        if new_pos not in seen_states:
            return new_pos

    return cur_pos


def part1(data):
    board = parse_data(data)
    board = fill_in_empty_spots(board)
    return calc_print_costs(board)


def find_complete_board_naive(board, start_pos, seen_boards):
    states = [(start_pos, set(), board)]

    found_board = None
    while states and not found_board:
        cur_pos, seen_states, cur_board = states.pop()
        if cur_pos in seen_states:
            if not '.' in cur_board.values():
                found_board = cur_board
        else:
            seen_states.add(cur_pos)
            seen_boards.add(state_board(cur_board))

            if cur_board[cur_pos] == '.':
                options = [o for o in get_options(cur_board, cur_pos)]
                if options:
                    for o in options:
                        new_pos = take_step(cur_pos, o, seen_states)

                        if new_pos in board and new_pos not in seen_states:
                            new_states = seen_states.copy()

                            new_board = cur_board.copy()
                            new_board[cur_pos] = o

                            options_for_all = all([len(get_options(cur_board, k)) > 0 for k, v in cur_board.items() if v == "."])

                            for k in [k for k, v in cur_board.items() if v == "."]:
                                match = get_exact_match(cur_board, k)
                                if match:
                                    cur_board[k] = match

                            if state_board(new_board) not in seen_boards and options_for_all:
                                states.append((new_pos, new_states, new_board))
                else:
                    line = get_exact_match(cur_board, cur_pos) or get_possible_match(cur_board, cur_pos)
                    if line:
                        cur_board[cur_pos] = line
                        cur_pos = take_step(cur_pos, line, seen_states)
                        states.append((cur_pos, seen_states, cur_board))
            else:
                cur_pos = take_step(cur_pos, cur_board[cur_pos], seen_states)
                states.append((cur_pos, seen_states, cur_board))

    return found_board, seen_boards


def forms_a_closed_loop(empty, char, board):
    pos_1, pos_2 = [add_diff(empty, s) for s in STEPS[char]]

    cur_pos = pos_2 if board[pos_1] == '.' else pos_1
    end_pos = pos_1 if cur_pos == pos_2 else pos_2
    seen_pos = set()
    seen_pos.add(empty)

    while board[cur_pos] != '.':
        seen_pos.add(cur_pos)
        cur_pos = take_step(cur_pos, board[cur_pos], seen_pos)

    return cur_pos == end_pos


def find_complete_board_with_rules(board):
    empty_spots = [k for k,v in board.items() if v == '.']

    for e in empty_spots:
        options = get_options(board, e)
        if len(options) == 1:
            board[e] = options[0]
        elif len(options) == 2:
            options = [o for o in options if not forms_a_closed_loop(e, o, board)]
            if len(options) == 1:
                board[e] = options[0]

    return board


def part2(data):
    board = parse_data(data)
    board = fill_in_empty_spots(board)

    while '.' in board.values():
        board = find_complete_board_with_rules(board)
        board = fill_in_empty_spots(board)

    return calc_print_costs(board)


if __name__ == '__main__':

    assert part1(test_2.splitlines()) == 50104
    assert part1(test_1.splitlines()) == 290521
    assert part1(test_3.splitlines()) == 1853455
    assert part2(test_1.splitlines()) == 662985
    assert part2(test_3.splitlines()) == 2663193

    with open('input') as f:
        data = f.read()

    print(part1(data.splitlines()))
    print(part2(data.splitlines()))

