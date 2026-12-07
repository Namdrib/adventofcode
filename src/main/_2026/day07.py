#!/usr/bin/python3
import math
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent.parent.parent))

from src.main.util import helpers


class Location:
    def __init__(
        self, name: str, coords: helpers.Point, parents: list, relation: str
    ) -> None:
        self.name = name
        self.coords = coords
        self.parents = parents
        self.relation = relation

    def locate(self, locations: dict) -> helpers.Point:
        """
        Return this location's coords. If it is unknown, work it out first by
        working backwards through its parents' coords

        :param locations: A dict of all the locations
        :type locations: dict
        :return: This Location's coordinates
        :rtype: helpers.Point
        """
        if self.coords is None:
            # This location is relative to its one parent
            if "," in self.relation:
                parent_coord = locations[self.parents[0]].locate(locations)
                p_x = parent_coord.x
                p_y = parent_coord.y

                my_x, my_y = [int(x) for x in self.relation.split(",")]

                self.coords = helpers.Point(p_x + my_x, p_y + my_y)

            # This location is between its two parents
            elif self.relation == "between":
                # Find the coords of the two parents
                left = locations[self.parents[0]].locate(locations)
                right = locations[self.parents[1]].locate(locations)

                # Calculate the mid-point of them
                new_x = math.floor((left.x + right.x) / 2)
                new_y = math.floor((left.y + right.y) / 2)

                # Update our own coords
                self.coords = helpers.Point(new_x, new_y)

            else:
                print(f"Unexpected relation {self.relation} {self.parents}")

        return self.coords

    def __str__(self) -> str:
        # We've been fully worked out
        if self.coords is not None:
            return f"{self.name} ({str(self.coords)})"

        # Give our position relative to our parent(s)
        return f"{self.name} {self.relation} {','.join(self.parents)}"


class Day07:
    """
    Solution for https://adventofcode.com/2026/day/7
    """

    def __init__(self) -> None:
        """
        Constructor
        """
        self.input: list = None

        self.locations: dict = {}

    def read_input(self) -> None:
        """
        Read input from stdin and parse it into a useful data structure
        In this case, each line is the name of a location, as well as its
        location OR its position relative to one or more other locations
        Valid options are:
        NAME is at X,Y
        NAME is [+-]X,[+-Y] from PARENT
        NAME is between PARENT1 and PARENT2
        Where each PARENT[12] is the name of that location
        """
        raw_input = sys.stdin.read()
        self.input = raw_input.splitlines()

        for item in self.input:
            tokens = item.split()

            name = tokens[0]
            coords = None
            parents = []
            relation = None

            if tokens[2] == "at":
                x, y = [int(x) for x in tokens[-1].split(",", 1)]
                coords = helpers.Point(x, y)

            elif tokens[2] == "between":
                parents = [tokens[3], tokens[5]]
                relation = "between"

            elif tokens[-2] == "from":
                relation = tokens[2]
                parents = [tokens[-1]]

            else:
                print(f"Bad input parsing for {item}")

            location = Location(name, coords, parents, relation)

            self.locations[name] = location

    def part_one(self) -> str:
        """
        Return the X,Y coordinates of the shovel as a string
        """
        shovel_location = self.locations["SHOVEL"].locate(self.locations)
        return f"{shovel_location.x},{shovel_location.y}"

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
    solver = Day07()
    solver.read_input()

    print(f"Part 1: {solver.part_one()}")
    print(f"Part 2: {solver.part_two()}")


if __name__ == "__main__":
    main()
