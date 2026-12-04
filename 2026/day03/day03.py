from pathlib import Path


def part1(is_test=False):
    filename = "test_input.txt" if is_test else "input.txt"

    matrix = []
    with (Path(__file__).parent / filename).open() as f:
        for line in f:
            matrix.append(line.strip())

    return _num_squares(matrix)


def part2(is_test=False):
    filename = "test_input.txt" if is_test else "input.txt"

    matrix = []
    with (Path(__file__).parent / filename).open() as f:
        for line in f:
            matrix.append(line.strip())

    return _num_squares(matrix) + _num_rotated_squares(matrix)


def _num_squares(matrix):
    last = len(matrix) - 1  # input is a square
    num_squares = 0
    for r, line in enumerate(matrix):
        if r < last:
            for c, char in enumerate(line):
                if c < last and char == "#":
                    for nc, nchar in enumerate(line[c + 1 :]):
                        edge_size = nc + 1
                        bottom_row = r + edge_size
                        if (
                            nchar == "#"
                            and bottom_row <= last
                            and matrix[bottom_row][c] == "#"
                            and matrix[bottom_row][c + edge_size] == "#"
                        ):
                            num_squares += 1

    return num_squares


def _num_rotated_squares(matrix):
    last = len(matrix) - 1  # input is a square
    num_rotated_squares = 0
    for r, line in enumerate(matrix):
        if r < last:
            for c, char in enumerate(line):
                if c < last and char == "#":
                    for r1, nline in enumerate(matrix[r + 1 :]):
                        if r1 < last:
                            for c1, nchar in enumerate(nline[c + 1 :]):
                                if nchar == "#":
                                    row_diff = r1 + 1
                                    col_diff = c1 + 1
                                    r2 = r + row_diff + col_diff
                                    c2 = c + col_diff - row_diff
                                    r3 = r + col_diff
                                    c3 = c - row_diff
                                    if (
                                        0 <= r2 <= last
                                        and 0 <= c2 <= last
                                        and 0 <= r3 <= last
                                        and 0 <= c3 <= last
                                        and matrix[r2][c2] == "#"
                                        and matrix[r3][c3] == "#"
                                    ):
                                        num_rotated_squares += 1

    return num_rotated_squares
