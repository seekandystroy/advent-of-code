from collections import deque
from itertools import product
from pathlib import Path
from re import fullmatch


def part1(is_test=False):
    filename = "test_input.txt" if is_test else "input.txt"

    with (Path(__file__).parent / filename).open() as f:
        buttons = _parse_buttons(f.readline())

    combos_of_two = product(buttons, repeat=2)
    combos_of_thr = product(buttons, repeat=3)
    seqs = [buttons] + list(combos_of_two) + list(combos_of_thr)

    return sum(set(map(_eval_sequence, seqs)))


def part2(is_test=False):
    filename = "test_input.txt" if is_test else "input.txt"

    with (Path(__file__).parent / filename).open() as f:
        buttons = _parse_buttons(f.readline())

    queue = deque([(0, button) for button in buttons])
    visited = {0: True}

    while len(queue) > 0:
        prev_res, button_to_press = queue.popleft()

        res = _eval_sequence_max_four_chars(str(prev_res), button_to_press)
        if res not in visited:
            for button in buttons:
                queue.append((res, button))

            visited[res] = True

    return sum(visited.keys())


def _parse_buttons(line):
    return [fullmatch(r"\[(.*)\]", button).group(1) for button in line.split()]


def _eval_sequence(sequence):
    display = "0"
    for op in sequence:
        if len(op) == 1:
            if display == "0":
                display = op
            else:
                display += op
        elif op == "oct":
            display = oct(int(display))[2:]
        elif op == "bksp":
            if len(display) == 1:
                display = "0"
            else:
                display = display[:-1]
        elif m := fullmatch(r"\*(\d)", op):
            display = str(int(display) * int(m.group(1)))
        elif m := fullmatch(r"\/(\d)", op):
            display = str(int(display) // int(m.group(1)))
        elif m := fullmatch(r"(\w)->(\w)", op):
            cur = m.group(1)
            new = m.group(2)
            display = display.replace(cur, new)

    return int(display)


def _eval_sequence_max_four_chars(prev_display, op):
    display = prev_display
    if len(op) == 1:
        if display == "0":
            display = op
        else:
            display += op
    elif op == "oct":
        display = oct(int(display))[2:]
    elif op == "bksp":
        if len(display) == 1:
            display = "0"
        else:
            display = display[:-1]
    elif m := fullmatch(r"\*(\d)", op):
        display = str(int(display) * int(m.group(1)))
    elif m := fullmatch(r"\/(\d)", op):
        display = str(int(display) // int(m.group(1)))
    elif m := fullmatch(r"(\w)->(\w)", op):
        cur = m.group(1)
        new = m.group(2)
        display = display.replace(cur, new)

    if len(display) > 4:
        display = prev_display

    return int(display)
