def part1(test=False):
    filename = "day01/" + ("test_input.txt" if test else "input.txt")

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

    return counts[0][1] * counts[1][1] * counts[2][1]
