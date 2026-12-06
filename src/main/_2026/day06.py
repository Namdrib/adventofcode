#!/usr/bin/python3
from copy import deepcopy
import math
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent.parent.parent))

from src.main.util import helpers


class Day06:
    """
    Solution for https://adventofcode.com/2026/day/6
    """

    def __init__(self) -> None:
        """
        Constructor
        """
        self.input: list = None

        self.grid: dict = {}

    def read_input(self) -> None:
        """
        Read input from stdin and parse it into a useful data structure
        In this case, each line is of the form X-Y[,Z1,...], where X is the
        source light, and Y, and optional Z1 (and subseuqent Z) are destination
        lights
        """
        raw_input = sys.stdin.read()
        self.input = raw_input.splitlines()

        for item in self.input:
            source, dests_raw = item.split("-")
            source = int(source)
            dests: list = [int(x) for x in dests_raw.split(",")]

            for dest in dests:
                if source in self.grid:
                    self.grid[source].append(dest)
                else:
                    self.grid[source] = [dest]

                if dest in self.grid:
                    self.grid[dest].append(source)
                else:
                    self.grid[dest] = [source]

        for source, dests in self.grid.items():
            print(f"{source} -> {dests}")
        print(f"{len(self.grid)=}")

    def find_middle_light(self) -> int:
        """
        Find the middle light by:
          - Make a copy of the original lights
          - Repeat this process until ther eis only 1 light left:
            - Delete all the border lgihts

        :return: The ID of the middle light
        :rtype: int
        """
        # Make a copy of the original lights adjacency matrix
        lights_copy: dict = deepcopy(self.grid)

        # For there to be exactly one centre light, the lights form a perfect
        # n*n grid, where n is odd
        # If the number of lights is n*n, then the length of a grid face is n
        # If the grid length is n, then we want to remove n/2 layers to reach
        # the centre
        # If there are 9 lights, there are arranged in a 3x3 grid, and we want
        # to remove the outer layer only
        num_lights: int = len(self.grid)
        grid_face_length = math.sqrt(num_lights)
        num_iterations = math.floor(grid_face_length / 2)

        for n in range(num_iterations):
            print(f"{n=}: {lights_copy=}")
            # Remove the outer layer of lights
            new_lights_copy: dict = deepcopy(lights_copy)

            for light, dests in lights_copy.items():
                # All the outer edges will only have 2 connections
                # All the outer corners will have 3
                if len(dests) in [2, 3]:
                    # Remove the light and all connections referring to it
                    new_lights_copy.pop(light)
                    for light2, dests2 in lights_copy.items():
                        if light in dests2:
                            try:
                                new_lights_copy[light2].remove(light)
                            except KeyError:
                                pass

            lights_copy = new_lights_copy

        return next(iter(lights_copy))

    def part_one(self) -> int:
        """
        Return the ID of the light in the middle of the grid
        """
        return self.find_middle_light()

    def part_two(self) -> str:
        """
        Return the ...
        """
        count: int = 0

        return count

def main() -> None:
    """
    Main
    """
    solver = Day06()
    solver.read_input()

    print(f"Part 1: {solver.part_one()}")
    print(f"Part 2: {solver.part_two()}")

if __name__ == "__main__":
    main()
