#!/usr/bin/python3
import math
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent.parent.parent))

from src.main.util import helpers


class Location:
    def __init__(
        self, name: str
    ) -> None:
        self.name: str = name
        self.coords: helpers.Point = None

        # My coordinates can by derived from my relationship with my parents
        # I can have more than one of the same type of relationship
        # For example, I can be between two different pairs of points, or be
        # relative to multiple points
        # Examples:
        # { ("A"): "+1,+2" } -> I am +1,+2 from A
        # { ("B", "C"): "between" } -> I am between B and C
        self.p_relations: dict = {}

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
            for parents, relation in self.p_relations.items():
                # This location is relative to its one parent
                if "," in relation:
                    parent_coord = locations[parents[0]].locate(locations)
                    if parent_coord:
                        p_x = parent_coord.x
                        p_y = parent_coord.y

                        my_x, my_y = [int(x) for x in relation.split(",")]

                        self.coords = helpers.Point(p_x + my_x, p_y + my_y)

                # This location is between its two parents
                elif relation == "between":
                    # Find the coords of the two parents
                    left = locations[parents[0]].locate(locations)
                    right = locations[parents[1]].locate(locations)

                    if left and right:

                        # Calculate the mid-point of them
                        new_x = math.floor((left.x + right.x) / 2)
                        new_y = math.floor((left.y + right.y) / 2)

                        # Update our own coords
                        self.coords = helpers.Point(new_x, new_y)

                else:
                    print(f"Unexpected relation {relation} {parents}")

        return self.coords

    def __str__(self) -> str:
        return f"{self.name} {self.coords} {self.p_relations}"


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

        # First pass: Create and store a Location object for each name
        # This is so we don't accidentally create duplicate objects for the same
        # name later
        for item in self.input:
            tokens = item.split()

            name = tokens[0]
            if name not in self.locations:
                self.locations[name] = Location(name)

            if tokens[2] == "between":
                name = tokens[3]
                if name not in self.locations:
                    self.locations[name] = Location(name)
                name = tokens[5]
                if name not in self.locations:
                    self.locations[name] = Location(name)

            elif tokens[3] == "from":
                name = tokens[-1]
                if name not in self.locations:
                    self.locations[name] = Location(name)

        # Second pass: Populate the now-created locations with information
        for item in self.input:
            tokens = item.split()

            name = tokens[0]
            location = self.locations[name]
            p_relations: dict = location.p_relations

            if tokens[2] == "at":
                x, y = [int(x) for x in tokens[-1].split(",", 1)]
                location.coords = helpers.Point(x, y)

            elif tokens[2] == "between":
                location.p_relations[(tokens[3], tokens[5])] = "between"

            elif tokens[-2] == "from":
                location.p_relations[(tokens[-1],)] = tokens[2]

            else:
                print(f"Bad input parsing for {item}")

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
