#!/usr/bin/python3
import math
import os
import sys
from collections import Counter

sys.path.append(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))

from util import helpers


class Day01:
    """
    Solution for https://adventofcode.com/2026/day/1
    """

    def __init__(self) -> None:
        """
        Constructor
        """
        self.input: list = None

    def read_input(self) -> None:
        """
        Read input from stdin and parse it into a useful data structure
        In this case, each line is an int representing an ID
        """
        raw_input = sys.stdin.read()
        self.input = raw_input.splitlines()

        self.containers: list = [int(item) for item in self.input]
        self.counts: Counter = Counter(self.containers)

    def part_one(self) -> int:
        """
        Return the product of the 3 most common IDs
        """
        top_3_ids: list = self.counts.most_common(3)
        return math.prod(x[0] for x in top_3_ids)

    def part_two(self) -> int:
        """
        Return the product of the 3 least common IDs
        """
        bottom_3_ids: list = self.counts.most_common()[:-4:-1]
        return math.prod(x[0] for x in bottom_3_ids)


def main() -> None:
    """
    Main
    """
    solver = Day01()
    solver.read_input()

    print(f"Part 1: {solver.part_one()}")
    print(f"Part 2: {solver.part_two()}")


if __name__ == "__main__":
    main()
