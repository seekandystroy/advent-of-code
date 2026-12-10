import argparse

from day01 import day01
from day02 import day02
from day03 import day03
from day04 import day04
from day05 import day05

parser = argparse.ArgumentParser(prog="Advent of Code 2026")
parser.add_argument("daypart")
parser.add_argument("-t", "--test", action="store_true")
args = parser.parse_args()

switcher = {
    "0101": day01.part1,
    "0102": day01.part2,
    "0201": day02.part1,
    "0202": day02.part2,
    "0301": day03.part1,
    "0302": day03.part2,
    "0401": day04.part1,
    "0402": day04.part2,
    "0501": day05.part1,
    "0502": day05.part2,
}

result = switcher.get(args.daypart, lambda: "Not implemented")(args.test)
print(result)
