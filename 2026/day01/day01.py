def part1(is_test=False):
    ids = __parse_ids_sorted(is_test)
    return ids[-1][1] * ids[-2][1] * ids[-3][1]


def part2(is_test=False):
    ids = __parse_ids_sorted(is_test)
    return ids[0][1] * ids[1][1] * ids[2][1]


def __parse_ids_sorted(is_test):
    filename = "day01/" + ("test_input.txt" if is_test else "input.txt")

    ids_count = {}
    with open(filename) as f:
        for line in f:
            id = int(line.strip())
            if id in ids_count:
                ids_count[id] += 1
            else:
                ids_count[id] = 1

    counts = list(zip(ids_count.values(), ids_count.keys()))
    counts.sort()

    return counts
