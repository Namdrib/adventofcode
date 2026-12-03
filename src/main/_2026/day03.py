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

    def has_square(self, x: int, y: int, dx: int, dy: int) -> bool:
        """
        Returns whether there is a square in the grid defined by a point (x,y)
        and offsets (dx,dy). For a perfect square, either dx or dy would be zero

        I used the following examples to work out the logic of generating a
        square from the (x,y) and (dx,dy).
        Situations covered:
        - A perfect square (dx == 0 or dy == 0)
        - A "clockwise" square (dx > dy)
        - An "anti-clockwise" square (dx < dy)
        There isn't a worked example for a diamond (dx == dy)

        Worked example of a rotated square at (x=0, y=0) with dx=4, dy=0
        (0,0)
            #...# (4,0)
            .....
            .....
            .....
            #...# (4,4)
        (0,4)

        - start (top-left):     (x,       y)
        - +1    (top-right):    (x+dx,    y+dy)
        - +2    (bottom-right): (x+dx-dy, y+dy+dx)
        - +3    (bottom-left):  (x-dy, y+dx)

        Worked example of a rotated square at (x=1, y=0) with dx=3, dy=1
               (1,0)
              .#...
              ....# (4,1)
              .....
        (0,3) #....
              ...#.
                 (3,4)

        - start (top-left):     (x,       y)
        - +1    (top-right):    (x+dx,    y+dy)
        - +2    (bottom-right): (x+dx-dy, y+dy+dx)
        - +3    (bottom-left):  (x-dy,    y+dx)

        Worked example of a rotated square at (x=4, y=0) with dx=2, dy=4
                  (4,0)
              ....#..
              .......
        (0,2) #......
              .......
              ......# (6,4)
              .......
              ..#....
                (2,6)

        - start (top-right):    (x,       y)
        - +1    (bottom-right): (x+dx,    y+dy)
        - +2    (bottom-left):  (x+dx-dy, y+dy+dx)
        - +3    (top-left):     (x-dy,    y+dx)

        :param x: The x co-ordinate to check for square
        :type x: int
        :param y: The y co-ordinate to check for square
        :type y: int
        :param dx: A positive amount to offset the original x co-ordinate by
        :type dx: int
        :param dy: A positive amount to offset the original y co-ordinate by
        :type dy: int
        :return: True if the given coordinates would form a square
        :rtype: bool
        """
        # One of the conditions of the method is that dx and dy must be >= 0
        if dx < 0 or dy < 0:
            return False

        # Only count squares with a size >= 1
        if dx == 0 and dy == 0:
            return False

        # Negative indices are valid in python, so won't cause an IndexError
        # Ignore phantom squares that would be cause by negative indices
        # These two are the only dimensions that need to be checked, given the
        # conditions laid out above, and the way the corners are built
        if x - dy < 0:
            return False
        if x + dx - dy < 0:
            return False

        try:
            corners: list = [
                self.grid[y][x],
                self.grid[y + dy][x + dx],
                self.grid[y + dy + dx][x + dx - dy],
                self.grid[y + dx][x - dy],
            ]
        except IndexError:
            return False

        try:
            is_square: bool = all(corner == "#" for corner in corners)
            if is_square:
                # print(f"Found square at {x=},{y=} with {dx=},{dy=}")
                pass
            return is_square
        except IndexError:
            return False

    def count_squares(self, part_two: bool = False) -> int:
        """
        Count the number of squares in self.grid

        If part_two is given, the squares may be rotated

        :param part_two: Whether to allow rotated squares to be counted, defaults to False
        :type part_two: bool, optional
        :return: The number of squares in self.grid
        :rtype: int
        """
        num_squares: float = 0.0

        # For each position in the grid
        for y, row in enumerate(self.grid):
            for x, _ in enumerate(row):
                if self.grid[y][x] == '#':
                    # For each size square that could start at the position, growing
                    # out to the bottom right
                    max_dy: int = len(self.grid) - y
                    max_dx: int = len(row) - x

                    if part_two:
                        # Calculate squares with offsets in both dimensions
                        for dy in range(0, max_dy):
                            for dx in range(0, max_dx):
                                # Ignore squares with size 0
                                if dy == 0 and dx == 0:
                                    continue

                                if self.has_square(x, y, dx, dy):
                                    # Hack to prevent double-counting a perfect
                                    # square, since the top-left corner and
                                    # bottom-right corners with flipped dx and dy
                                    # will result in the same square
                                    if dy == 0 or dx == 0:
                                        num_squares += 0.5
                                    else:
                                        num_squares += 1

                    else:
                        # The size is effectively an offset in only one dimension
                        for size in range(1, min(max_dx, max_dy)):
                            if self.has_square(x, y, size, 0):
                                num_squares += 1

        return int(num_squares)

    def part_one(self) -> int:
        """
        Return the number of perfect squares formed by # in the grid
        """
        return self.count_squares(False)

    def part_two(self) -> int:
        """
        Return the number of rotated squares formed by # in the grid
        """
        return self.count_squares(True)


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
