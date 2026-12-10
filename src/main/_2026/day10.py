#!/usr/bin/python3
from queue import Queue
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent.parent.parent))

from src.main.util import helpers


class Day10:
    """
    Solution for https://adventofcode.com/2026/day/10
    """

    def __init__(self) -> None:
        """
        Constructor
        """
        self.input: list = None

        self.regions: list = None

    def read_input(self) -> None:
        """
        Read input from stdin and parse it into a useful data structure
        In this case, each line ...
        """
        raw_input = sys.stdin.read()
        self.input = raw_input.splitlines()

        self.regions = []
        current_grid: list = []
        for item in self.input:
            if item == "":
                self.regions.append(current_grid)
                current_grid = []
            else:
                current_grid.append(item)

        self.regions.append(current_grid)

        for i, grid in enumerate(self.regions):
            print(f"Looking at grid {i}")
            for row in grid:
                print(row)
            print()

    def find_points_of_interest(self, region: list):

        # Find all robot positions
        robot_positions: list = []
        # Robots seem to always be in the first non-wall row
        row: int = 1
        for x, char in enumerate(region[row]):
            if char == "@":
                robot_positions.append(helpers.Point(x, row))

        # Find all shelter positions
        shelter_positions: list = []
        # Shelters seem to always be in the last non-wall row
        row: int = -2
        for x, char in enumerate(region[row]):
            if char == "S":
                shelter_positions.append(helpers.Point(x, len(region) + row))

        return robot_positions, shelter_positions

    def solve_grid(
        self,
        grid: list,
        robot_pos: helpers.Point,
        shelter_pos: helpers.Point
    ) -> int:

        fringe: Queue = Queue()
        fringe.put((robot_pos, 0))

        seen: set = set()

        while fringe.qsize() != 0:
            current: tuple = fringe.get()
            if current[0] == shelter_pos:
                print(f"Solved for {robot_pos=}, {shelter_pos=}: {current[1]}")
                return current[1]

            for neighbour in helpers.get_neighbours(current[0].x, current[0].y, grid, helpers.cardinal_directions):
                if grid[neighbour.y][neighbour.x] != "#":
                    if neighbour not in seen:
                        fringe.put((neighbour, current[1]+1))

            seen.add(current[0])

    def part_one(self) -> int:
        """
        For each region, find out the total number of steps required to move all
        robots in that region to a shelter
        Find the product of these numbers
        """
        count: int = 1

        for i, region in enumerate(self.regions):
            print(f"Looking at region {i} (p1)")
            robot_positions, shelter_positions = self.find_points_of_interest(region)

            region_value: int = 0
            for robot_pos, shelter_pos in zip(robot_positions, shelter_positions):
                region_value += self.solve_grid(region, robot_pos, shelter_pos)

            count *= region_value

        return count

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
    solver = Day10()
    solver.read_input()

    print(f"Part 1: {solver.part_one()}")
    print(f"Part 2: {solver.part_two()}")

if __name__ == "__main__":
    main()
