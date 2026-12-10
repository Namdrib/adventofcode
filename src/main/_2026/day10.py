#!/usr/bin/python3
from queue import PriorityQueue
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent.parent.parent))

from src.main.util import helpers

class Node:
    def __init__(self, position: helpers.Point, target: helpers.Point, running_cost: int) -> None:
        self.position = position
        self.target = target
        self.running_cost = running_cost

    def is_on_target(self) -> bool:
        return self.position == self.target

    def min_remaining_cost(self) -> int:
        return abs(self.position.x - self.target.x) + abs(self.position.y - self.target.x)

    def total_cost(self) -> int:
        return self.running_cost + self.min_remaining_cost()

    def __lt__(self, other):
        return self.total_cost() < other.total_cost()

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
        fringe: PriorityQueue = PriorityQueue()
        fringe.put(Node(robot_pos, shelter_pos, 0))

        seen: set = set()

        while fringe.qsize() != 0:
            current: Node = fringe.get()
            if current.is_on_target():
                return current.running_cost

            for neighbour in helpers.get_neighbours(
                current.position.x,
                current.position.y,
                grid,
                helpers.cardinal_directions
            ):
                if grid[neighbour.y][neighbour.x] == "#":
                    continue
                if neighbour in seen:
                    continue

                fringe.put(Node(neighbour, shelter_pos, current.running_cost + 1))

            seen.add(current.position)

    def part_one(self) -> int:
        """
        For each region, find out the total number of steps required to move all
        robots in that region to a shelter
        Find the product of these numbers
        """
        count: int = 1

        for region in self.regions:
            robot_positions, shelter_positions = self.find_points_of_interest(region)

            num_instructions: int = 0
            for robot_pos, shelter_pos in zip(robot_positions, shelter_positions):
                num_instructions += self.solve_grid(region, robot_pos, shelter_pos)

            count *= num_instructions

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
