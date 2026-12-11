#!/usr/bin/python3
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent.parent.parent))

from src.main.util import helpers


class Day11:
    """
    Solution for https://adventofcode.com/2026/day/11
    """

    def __init__(self) -> None:
        """
        Constructor
        """
        self.input: list = None

        self.instructions: list = None

    def read_input(self) -> None:
        """
        Read input from stdin and parse it into a useful data structure
        In this case, each line ...
        """
        raw_input = sys.stdin.read()
        self.input = raw_input.splitlines()

        self.instructions = []

        for item in self.input:
            self.instructions.append(item)

    def run_program(self, starting_value: int) -> int:
        acc: int = starting_value

        for inst in self.instructions:
            tokens: list = inst.split()

            if len(tokens) == 9:
                assert tokens[5] == "if"
                assert tokens[6] == "acc"

                # Evaluate the conditional
                sign = tokens[7]
                rhs = int(tokens[8])

                # Determine whether the calculation and assignment should run
                to_execute = acc < rhs if sign == "<" else acc > rhs
                if not to_execute:
                    continue

            # Evaluate the calculation and assignment
            lhs = tokens[2]
            op = tokens[3]
            rhs = tokens[4]

            if lhs == "acc":
                lhs = acc
                rhs = int(rhs)
            if rhs == "acc":
                rhs = acc
                lhs = int(lhs)

            result = lhs + rhs if op == "+" else lhs - rhs
            acc = result

        return acc

    def part_one(self) -> int:
        """
        Return the result of acc after running the program on 2026
        """
        return self.run_program(2026)

    def part_two(self) -> int:
        """
        Return the ...
        """
        count: int = 0

        return count


def main() -> None:
    """
    Main
    """
    solver = Day11()
    solver.read_input()

    print(f"Part 1: {solver.part_one()}")
    print(f"Part 2: {solver.part_two()}")


if __name__ == "__main__":
    main()
