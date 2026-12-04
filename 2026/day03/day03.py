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
    max = len(matrix) - 1  # input is a square
    num_squares = 0
    for r, line in enumerate(matrix):
        if r < max:
            for c, char in enumerate(line):
                if c < max and char == "#":
                    for nc, nchar in enumerate(line[c + 1 :]):
                        edge_size = nc + 1
                        bottom_row = r + edge_size
                        if (
                            nchar == "#"
                            and bottom_row <= max
                            and matrix[bottom_row][c] == "#"
                            and matrix[bottom_row][c + edge_size] == "#"
                        ):
                            num_squares += 1

    return num_squares


def _num_rotated_squares(matrix):
    max = len(matrix) - 1  # input is a square
    num_rotated_squares = 0
    for r, line in enumerate(matrix):
        if r < max:
            for c, char in enumerate(line):
                if c < max and char == "#":
                    for r1, nline in enumerate(matrix[r + 1 :]):
                        if r1 < max:
                            for c1, nchar in enumerate(nline[c + 1 :]):
                                if nchar == "#":
                                    try:
                                        row_diff = r1 + 1
                                        col_diff = c1 + 1
                                        r2 = r + row_diff + col_diff
                                        c2 = c + col_diff - row_diff
                                        r3 = r + col_diff
                                        c3 = c - row_diff
                                        if (
                                            r2 >= 0
                                            and r2 <= max
                                            and c2 >= 0
                                            and c2 <= max
                                            and r3 >= 0
                                            and r3 <= max
                                            and c3 >= 0
                                            and c3 <= max
                                            and matrix[r2][c2] == "#"
                                            and matrix[r3][c3] == "#"
                                        ):
                                            num_rotated_squares += 1
                                    except IndexError:
                                        continue

    return num_rotated_squares
