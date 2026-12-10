#!/usr/bin/python3
from collections import defaultdict
from queue import PriorityQueue, Queue
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent.parent.parent))

from src.main.util import helpers

def high_cost():
    return lambda: 9e9

class Region:
    def __init__(self, grid: list):
        self.grid = grid

        self.robot_positions = []
        self.shelter_positions = []

        # Lookup of {helpers.Point: distance to shelter}
        # This is used in each Node's remaining cost heuristic for the A*
        # algorithm
        self.cost_lookup_table: defaultdict = defaultdict(high_cost)

        self.find_points_of_interest()
        self.populate_cost_lookup_table()

    def find_points_of_interest(self) -> None:
        # Find all robot positions
        self.robot_positions = []
        # Robots seem to always be in the first non-wall row
        row: int = 1
        for x, char in enumerate(self.grid[row]):
            if char == "@":
                self.robot_positions.append(helpers.Point(x, row))

        # Find all shelter positions
        self.shelter_positions = []
        # Shelters seem to always be in the last non-wall row
        row: int = -2
        for x, char in enumerate(self.grid[row]):
            if char == "S":
                self.shelter_positions.append(helpers.Point(x, len(self.grid) + row))

    def populate_cost_lookup_table(self) -> None:
        for shelter_pos in self.shelter_positions:

            fringe: Queue = Queue()
            fringe.put((shelter_pos, 0))

            seen: set = set()

            while fringe.qsize() != 0:
                current: tuple = fringe.get()
                self.cost_lookup_table[current[0]] = current[1]

                for neighbour in helpers.get_neighbours(current[0].x, current[0].y, self.grid):
                    if self.grid[neighbour.y][neighbour.x] == "#":
                        continue
                    if neighbour in seen:
                        continue

                    fringe.put((neighbour, current[1]+1))

                seen.add(current[0])

class Node:
    def __init__(self, position: helpers.Point, target: helpers.Point, remaining_cost_lookup: defaultdict, running_cost: int) -> None:
        # The current position
        self.position: helpers.Point = position

        # The target's position
        self.target: helpers.Point = target

        # A lookup table of costs - used to determine the A* heuristic
        self.remaining_cost_lookup: dict = remaining_cost_lookup

        # The total cost so far
        self.running_cost: int = running_cost

    def is_on_target(self) -> bool:
        return self.position == self.target

    def remaining_cost(self) -> int:
        return self.remaining_cost_lookup[self.position]

    def total_cost(self) -> int:
        return self.running_cost + self.remaining_cost()

    def __lt__(self, other):
        return self.total_cost() < other.total_cost()

class NodeBroadcast:
    def __init__(self, positions: list, targets: list, remaining_cost_lookup: dict, running_cost: int):
        self.positions: list = positions
        self.targets: list = targets
        self.remaining_cost_lookup: dict = remaining_cost_lookup
        self.running_cost = running_cost

    def is_on_target(self) -> bool:
        return all(
            p in self.targets for p in self.positions
        )

    def min_remaining_cost(self) -> int:
        return max(
            self.remaining_cost_lookup[p] for p in self.positions
        )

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
                self.regions.append(Region(current_grid))
                current_grid = []
            else:
                current_grid.append(item)

        self.regions.append(Region(current_grid))

    def solve_grid(
        self,
        region: Region,
        robot_pos: helpers.Point,
        shelter_pos: helpers.Point,
    ) -> int:
        fringe: PriorityQueue = PriorityQueue()
        fringe.put(Node(robot_pos, shelter_pos, region.cost_lookup_table, 0))

        seen: set = set()

        while fringe.qsize() != 0:
            current: Node = fringe.get()
            if current.is_on_target():
                return current.running_cost

            for neighbour in helpers.get_neighbours(
                current.position.x,
                current.position.y,
                region.grid,
                helpers.cardinal_directions
            ):
                if region.grid[neighbour.y][neighbour.x] == "#":
                    continue
                if neighbour in seen:
                    continue

                fringe.put(Node(neighbour, shelter_pos, region.cost_lookup_table, current.running_cost + 1))

            seen.add(current.position)

    def solve_region_broadcast(
        self,
        region: Region,
    ) -> int:
        fringe: PriorityQueue = PriorityQueue()
        n: NodeBroadcast = NodeBroadcast(region.robot_positions, region.shelter_positions, region.cost_lookup_table, 0)
        fringe.put(n)

        seen: set = set()

        while fringe.qsize() != 0:
            current: NodeBroadcast = fringe.get()

            # All robots are in a shelter simultaneously
            if current.is_on_target():
                print(f"Solved for {region.robot_positions=}, {region.shelter_positions=}: {current.running_cost}")
                return current.running_cost

            # For each direction
            for direction in helpers.cardinal_directions:

                # This is going into the node
                next_robot_positions: list = []

                # Try to apply the direction to each robot
                for robot_position in current.positions:
                    next_x: int = robot_position.x + helpers.direction_to_coords_map[direction]["x"]
                    next_y: int = robot_position.y + helpers.direction_to_coords_map[direction]["y"]

                    # Don't move if next position would be a wall
                    if region.grid[next_y][next_x] == "#":
                        next_robot_positions.append(robot_position)
                    else:
                        next_robot_positions.append(helpers.Point(next_x, next_y))

                # Skip operations that would have done nothing
                if next_robot_positions == current.positions:
                    continue

                if tuple(next_robot_positions) in seen:
                    continue

                fringe.put(NodeBroadcast(next_robot_positions, region.shelter_positions, region.cost_lookup_table, current.running_cost + 1))

            seen.add(tuple(current.positions))

    def part_one(self) -> int:
        """
        For each region, find out the total number of steps required to move all
        robots in that region to a shelter
        Find the product of these numbers
        """
        count: int = 1

        for region in self.regions:

            num_instructions: int = 0
            for robot_pos, shelter_pos in zip(region.robot_positions, region.shelter_positions):
                num_instructions += self.solve_grid(region, robot_pos, shelter_pos)

            count *= num_instructions

        return count

    def part_two(self) -> int:
        """
        Return the same as part 1, but if sending commands to all robots
        simultaneously such that they all end up at a shelter at the same time
        """
        count: int = 1

        for i, region in enumerate(self.regions):
            print(f"Looking at region {i} (p2)")
            num_instructions: int = self.solve_region_broadcast(region)
            count *= num_instructions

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
