from collections import Counter
from math import prod
from pathlib import Path


def part1(is_test=False):
    ids = _parse_ids_sorted(is_test)
    return prod(ids[:3])


def part2(is_test=False):
    ids = _parse_ids_sorted(is_test)
    return prod(ids[-3:])


def _parse_ids_sorted(is_test):
    filename = "test_input.txt" if is_test else "input.txt"

    with (Path(__file__).parent / filename).open() as f:
        counts = Counter(int(line) for line in f)

    return [id_ for id_, _ in counts.most_common()]
