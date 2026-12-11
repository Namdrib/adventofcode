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

        self.grid_neighbours: dict = {}

        self.robot_positions = []
        self.shelter_positions = []

        # Lookup of {helpers.Point: distance to shelter}
        # This is used in each Node's remaining cost heuristic for the A*
        # algorithm
        self.cost_lookup_table: defaultdict = defaultdict(high_cost)

        self.find_points_of_interest()
        self.populate_cost_lookup_table()
        self.populate_grid_neighbours()

    def find_points_of_interest(self) -> None:
        """
        Store the location of each robot and shelter

        Makes the following assumptions:
        - Robots are always in the first non-wall row
        - Shelters are always in the last non-wall row
        - Each robot has exactly one corresponding shelter
            - Robots cannot cross into each others paths
        - The first robot (left to right) always corresponds with the first
          shelter (left to right), and so on
        """
        # Find all robot positions
        self.robot_positions = []
        row: int = 1
        for x, char in enumerate(self.grid[row]):
            if char == "@":
                self.robot_positions.append(helpers.Point(x, row))

        # Find all shelter positions
        self.shelter_positions = []
        row: int = -2
        for x, char in enumerate(self.grid[row]):
            if char == "S":
                self.shelter_positions.append(helpers.Point(x, len(self.grid) + row))

    def populate_cost_lookup_table(self) -> None:
        """
        Pre-calculate a lookup table of every reachable position and the cost to
        get from that position to a shelter

        Use BFS starting from each shelter to visit all reachable locations

        This is used as input for each Node's A* remaining distance heuristic
        """
        for shelter_pos in self.shelter_positions:

            fringe: Queue = Queue()
            # tuple(helpers.Point, distance to shelter)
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

                    fringe.put((neighbour, current[1] + 1))

                seen.add(current[0])

    def populate_grid_neighbours(self) -> None:
        for y, row in enumerate(self.grid):
            for x, _ in enumerate(row):
                current = helpers.Point(x, y)
                for direction in helpers.cardinal_directions:
                    # Try to apply the direction to each robot
                    next_x: int = x + helpers.direction_to_coords_map[direction]["x"]
                    next_y: int = y + helpers.direction_to_coords_map[direction]["y"]
                    if not helpers.in_range_2d(self.grid, next_x, next_y):
                        continue

                    neighbour = helpers.Point(next_x, next_y)
                    self.grid_neighbours[(current, direction)] = current if self.grid[next_y][next_x] == "#" else neighbour

    def solve_robot_individual(
        self,
        robot_pos: helpers.Point,
        shelter_pos: helpers.Point,
    ) -> int:
        """
        Return the number of instructions required to send a specific robot to
        its shelter

        Uses A*

        :return: Number of instructions
        :rtype: int
        """
        fringe: PriorityQueue = PriorityQueue()
        fringe.put(Node(robot_pos, shelter_pos, self.cost_lookup_table, 0))

        seen: set = set()

        while fringe.qsize() != 0:
            current: Node = fringe.get()
            if current.is_on_target():
                return current.running_cost

            for direction in helpers.cardinal_directions:
                neighbour = self.grid_neighbours[(current.position, direction)]

                if self.grid[neighbour.y][neighbour.x] == "#":
                    continue
                if neighbour in seen:
                    continue

                fringe.put(Node(neighbour, shelter_pos, self.cost_lookup_table, current.running_cost + 1))

            seen.add(current.position)

        return -1

    def solve_individual(self) -> int:
        """
        Return the total number of instructions required to send each robot to
        its shelter individually

        :return: Number of instructions
        :rtype: int
        """
        total_instructions: int = 0
        for robot_pos, shelter_pos in zip(self.robot_positions, self.shelter_positions):
            total_instructions += self.solve_robot_individual(robot_pos, shelter_pos)

        return total_instructions

    def solve_broadcast(self) -> int:
        """
        Return the number of instructions required to send all bots to their
        shelters if sending instructions to all robots simultaneously

        Uses A*

        :return: Number of instructions
        :rtype: int
        """
        fringe: PriorityQueue = PriorityQueue()
        n: NodeBroadcast = NodeBroadcast(self.robot_positions, self.shelter_positions, self.cost_lookup_table, 0)
        fringe.put(n)

        seen: set = set()

        while fringe.qsize() != 0:
            current: NodeBroadcast = fringe.get()

            # All robots are in a shelter simultaneously
            if current.is_on_target():
                print(f"Solved for {self.robot_positions=}, {self.shelter_positions=}: {current.running_cost}")
                return current.running_cost

            # For each direction
            for direction in helpers.cardinal_directions:

                # This is going into the node
                next_robot_positions: list = []

                # Try to apply the direction to each robot
                for robot_position in current.positions:
                    next_robot_positions.append(self.grid_neighbours[(robot_position, direction)])

                # Skip operations that would have done nothing
                if next_robot_positions == current.positions:
                    continue

                if tuple(next_robot_positions) in seen:
                    continue

                fringe.put(NodeBroadcast(next_robot_positions, self.shelter_positions, self.cost_lookup_table, current.running_cost + 1))

            seen.add(tuple(current.positions))

        return -1

class Node:
    """
    A class to represent a graph state for a single robot
    """
    def __init__(self, position: helpers.Point, target: helpers.Point, remaining_cost_lookup: defaultdict, running_cost: int) -> None:
        """
        _summary_

        :param position: The current position of this robot
        :type position: helpers.Point
        :param target: The location of the shelter. Used to determine when to stop
        :type target: helpers.Point
        :param remaining_cost_lookup: A remaining cost heuristic lookup for A*. Keyed on helpers.Point
        :type remaining_cost_lookup: defaultdict
        :param running_cost: Total cost so far
        :type running_cost: int
        """
        self.position: helpers.Point = position
        self.target: helpers.Point = target
        self.remaining_cost_lookup: dict = remaining_cost_lookup
        self.running_cost: int = running_cost

    def is_on_target(self) -> bool:
        return self.position == self.target

    def min_remaining_cost(self) -> int:
        """
        Return a heuristic for the remaining cost for this robot to move to its
        shelter

        In this case, because this is pre-solvable and exact, it can come from a
        lookup table where each location has a pre-calculated distance to the
        shelter

        :return: The exact cost to move from the current position to the shelter
        :rtype: int
        """
        return self.remaining_cost_lookup[self.position]

    def total_cost(self) -> int:
        return self.running_cost + self.min_remaining_cost()

    def __lt__(self, other: Node):
        """
        Return whether this Node is less than another node based on total cost
        so far and remaining cost

        This is defined so it can be used in a priority queue

        :param other: The other object to compare against
        :type other: Node
        :return: True if this has a lower total cost
        :rtype: bool
        """
        return self.total_cost() < other.total_cost()

class NodeBroadcast:
    """
    A class to represent a graph state for all robots at the same time
    """
    def __init__(self, positions: list, targets: list, remaining_cost_lookup: dict, running_cost: int):
        """
        _summary_

        :param positions: The current positions of all robots
        :type positions: list
        :param targets: The positions of all the shelters. One for each robot
        :type targets: list
        :param remaining_cost_lookup: A remaining cost heuristic lookup for A*. Keyed on helpers.Point
        :type remaining_cost_lookup: defaultdict
        :param running_cost: Total cost so far. Because this is broadcasting, it
        doesn't matter how many robots there are - instructions apply to all
        robots
        :type running_cost: int
        """
        self.positions: list = positions
        self.targets: list = targets
        self.remaining_cost_lookup: dict = remaining_cost_lookup
        self.running_cost = running_cost

    def is_on_target(self) -> bool:
        """
        Returns true iff every robot is on a shelter simultaneously

        :return: Whether every robot is on a shelter simultaneously
        :rtype: bool
        """
        return all(
            p in self.targets for p in self.positions
        )

    def min_remaining_cost(self) -> int:
        """
        Return a heuristic for the remaining cost for all robots to move to
        their shelters

        Take the distance of the robot furthest away from its shelter

        :return: The exact cost to move the furthest robot away from its shelter
        to its shelter
        :rtype: int
        """
        return max(
            self.remaining_cost_lookup[p] for p in self.positions
        )

    def total_cost(self) -> int:
        return self.running_cost + self.min_remaining_cost()

    def __lt__(self, other):
        """
        Return whether this Node is less than another node based on total cost
        so far and remaining cost

        This is defined so it can be used in a priority queue

        :param other: The other object to compare against
        :type other: NodeBroadcast
        :return: True if this has a lower total cost
        :rtype: bool
        """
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
        In this case, the full input is a set of grids, each separated by an
        empty line
        The grids may be:
        - . paths
        - # crystals
        - @ robots
        - S shelters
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

    def part_one(self) -> int:
        """
        For each region, find out the total number of steps required to move all
        robots in that region to a shelter
        Find the product of these numbers
        """
        count: int = 1

        for region in self.regions:
            count *= region.solve_individual()

        return count

    def part_two(self) -> int:
        """
        Return the same as part 1, but if sending commands to all robots
        simultaneously such that they all end up at a shelter at the same time
        """
        count: int = 1

        for region in self.regions:
            count *= region.solve_broadcast()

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
