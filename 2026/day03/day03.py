from pathlib import Path


def part1(is_test=False):
    filename = "test_input.txt" if is_test else "input.txt"

    matrix = []
    with (Path(__file__).parent / filename).open() as f:
        for line in f:
            matrix.append(line.strip())

    return _num_squares(matrix)


def _num_squares(matrix):
    max_row = len(matrix) - 1
    max_col = len(matrix[0]) - 1
    num_squares = 0
    for r, line in enumerate(matrix):
        if r < max_row:
            for c, char in enumerate(line):
                if c < max_col and char == "#":
                    for nc, nchar in enumerate(line[c + 1 :]):
                        edge_size = nc + 1
                        bottom_row = r + edge_size
                        if (
                            nchar == "#"
                            and bottom_row <= max_row
                            and matrix[bottom_row][c] == "#"
                            and matrix[bottom_row][c + edge_size] == "#"
                        ):
                            num_squares += 1

    return num_squares
