from pathlib import Path


def part1(is_test=False):
    filename = "test_input1.txt" if is_test else "input.txt"

    with (Path(__file__).parent / filename).open() as f:
        return sum(map(_min_instructions, [line.strip() for line in f]))


def part2(is_test=False):
    filename = "test_input2.txt" if is_test else "input.txt"

    with (Path(__file__).parent / filename).open() as f:
        return _min_instructions("".join([line.strip() for line in f]))


def _min_instructions(line):
    max_len = len(line)
    cur_size = 0
    found = False

    while not found and cur_size < max_len:
        cur_size += 1
        instructions = ["?"] * cur_size

        for i, ins in enumerate(line):
            pos_needed = i % cur_size
            cur = instructions[pos_needed]

            if ins != "?":
                if cur == "?":
                    instructions[pos_needed] = ins
                elif cur != ins:
                    break

            if i == max_len - 1:
                found = True

    return len(instructions if found else line)
