from collections import Counter
from pathlib import Path


def part1(is_test=False):
    filename = "test_input.txt" if is_test else "input.txt"
    with (Path(__file__).parent / filename).open() as f:
        program = f.readline().strip()

    return _calculate_distance(program)


def part2(is_test=False):
    filename = "test_input.txt" if is_test else "input.txt"
    with (Path(__file__).parent / filename).open() as f:
        program = f.readline().strip()

    counts = Counter(program)
    rearranged_program = (
        "r" * counts["r"]
        + "v" * counts["v"]
        + "b" * counts["b"]
        + "g" * counts["g"]
        + "y" * counts["y"]
        + "o" * counts["o"]
    )

    return _calculate_distance(rearranged_program)


def _calculate_distance(program):
    # sequence is roygbv
    # mapped to   012345
    pos = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    cur = 0
    distance = 0
    for char in program:
        nxt = pos[char]
        if nxt == cur:
            distance += 6
        elif nxt > cur:
            distance += nxt - cur
        else:
            distance += 6 - (cur - nxt)

        cur = nxt

    return distance
