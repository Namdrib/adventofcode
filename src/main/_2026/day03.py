#!/usr/bin/python3
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent.parent.parent))

from src.main.util import helpers


class Day03:
    """
    Solution for https://adventofcode.com/2026/day/3
    """

    def __init__(self) -> None:
        """
        Constructor
        """
        self.input: list = None
        self.grid: list = None

    def read_input(self) -> None:
        """
        Read input from stdin and parse it into a useful data structure
        In this case, each is a string representing a row in a 2D grid
        Each character is either empty (.) or a tree (#)
        """
        raw_input = sys.stdin.read()
        self.input = raw_input.splitlines()

        self.grid = []
        for item in self.input:
            self.grid.append(list(item))

        for row in self.grid:
            print(row)

    def has_square(self, x: int, y: int, size: int) -> bool:
        corners: list = [
            self.grid[y][x],
            self.grid[y + size][x],
            self.grid[y][x + size],
            self.grid[y + size][x + size],
        ]

        try:
            is_square: bool = all(corner == "#" for corner in corners)
            if is_square:
                print(f"Found square at {x=},{y=} with {size=}")
            return is_square
        except IndexError:
            return False

    def count_squares(self) -> int:
        num_squares: int = 0

        # For each position in the grid
        for y, row in enumerate(self.grid):
            for x, _ in enumerate(row):
                # For each size square that could start at the position, growing
                # out to the bottom right
                max_dy: int = len(self.grid) - y
                max_dx: int = len(row) - x

                for size in range(1, min(max_dx, max_dy)):
                    if self.has_square(x, y, size):
                        num_squares += 1

        return num_squares

    def part_one(self) -> int:
        """
        Return the number of perfect squares formed by # in the grid
        """
        return self.count_squares()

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
    solver = Day03()
    solver.read_input()

    print(f"Part 1: {solver.part_one()}")
    print(f"Part 2: {solver.part_two()}")


if __name__ == "__main__":
    main()
