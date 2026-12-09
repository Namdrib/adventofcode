#!/usr/bin/python3
import math
import sys
from collections import defaultdict
from copy import deepcopy
from pathlib import Path
from queue import Queue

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
        # Adjacency list of each light's ID and which other lights it's
        # connected to
        self.adj_list: defaultdict = defaultdict(list)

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
                self.adj_list[source].append(dest)
                self.adj_list[dest].append(source)

        for source, dests in self.adj_list.items():
            print(f"{source} -> {dests}")

    def find_middle_light(self) -> int:
        """
        Find the middle light by:
          - Make a copy of the original lights
          - Repeat this process until there is only 1 light left:
            - Delete all the border lgihts

        :return: The ID of the middle light
        :rtype: int
        """
        # Make a copy of the original lights adjacency matrix
        lights_copy: dict = deepcopy(self.adj_list)

        # For there to be exactly one centre light, the lights form a perfect
        # n*n grid, where n is odd
        # If the number of lights is n*n, then the length of a grid face is n
        # If the grid length is n, then we want to remove n/2 layers to reach
        # the centre
        # If there are 9 lights, there are arranged in a 3x3 grid, and we want
        # to remove the outer layer only
        num_lights: int = len(self.adj_list)
        grid_face_length = math.sqrt(num_lights)
        num_iterations = math.floor(grid_face_length / 2)

        for n in range(num_iterations):
            # Remove the outer layer of lights
            new_lights_copy: dict = deepcopy(lights_copy)

            for light, dests in lights_copy.items():
                # All the outer edges will have 3 connections
                # All the outer corners will have 2
                if len(dests) in [2, 3]:
                    # Remove the light and all connections referring to it
                    new_lights_copy.pop(light)
                    for light2, dests2 in lights_copy.items():
                        if light in dests2:
                            try:
                                new_lights_copy[light2].remove(light)
                            except KeyError, ValueError:
                                pass

            lights_copy = new_lights_copy

        return next(iter(lights_copy))

    def steps_to_ids(self, adj_list: dict, start_id: int, target_ids: list) -> dict:
        """
        For a given start ID, find the individual Manhattan distance to each of
        the listed target IDs
        Return a dict of {target_id: manhattan_distance}

        :param adj_list: Adjacency list of each ID and all the connected IDs
        :type adj_list: dict
        :param start_id: The ID of a starting point in the grid of lights
        :type start_id: int
        :param target_ids: The IDs to find distances to
        :type target_ids: list
        :return: Manhattan distance to each of the target IDs
        :rtype: dict
        """
        # From the start ID, perform breadth-first search until all the target
        # IDs have been seen
        # Keep track of how many steps it takes to reach each target ID

        # Each element of the queue is a tuple of (ID, cumulative distance)
        # Since the cost/distance from a given ID to any neighbour is always 1,
        # there's no need for a priority queue
        fringe: Queue = Queue()
        fringe.put((start_id, 0))
        seen: set = set()

        distances: dict = {}

        while fringe.qsize() != 0:
            current: tuple = fringe.get()

            if current[0] in seen:
                continue

            # Found a target, record the distance so far
            if current[0] in target_ids:
                distances[current[0]] = current[1]

            # Found all our targets, exit early
            if len(distances) == len(target_ids):
                break

            # Check all neighbours
            for neighbour_id in adj_list[current[0]]:
                fringe.put((neighbour_id, current[1] + 1))

            seen.add(current[0])

        return distances

    def find_possible_coordinates_of_id(self, target_id: int, reference_points: dict):
        distances_to_reference_points: dict = self.steps_to_ids(
            self.adj_list, target_id, reference_points.keys()
        )

        reachable_locations: list = []
        for ref_id, distance in distances_to_reference_points.items():
            print(f"Generating all points exactly {distance} steps from {ref_id}")
            all_reachable_points: set = helpers.get_grid_diamond(
                reference_points[ref_id].x, reference_points[ref_id].y, distance
            )
            inner_reachable_points: set = helpers.get_grid_diamond(
                reference_points[ref_id].x, reference_points[ref_id].y, distance - 1
            )

            # A set of tuple(x, y) of each point exactly distance steps away
            outer_reachable_points: set = all_reachable_points - inner_reachable_points
            reachable_locations.append(outer_reachable_points)

        # At this point, there might be multiple candidate locations
        candidate_locations: set = set.intersection(*reachable_locations)
        print(f"Possible locations for {target_id=}: {candidate_locations=}")
        return candidate_locations

    def part_one(self) -> int:
        """
        Return the ID of the light in the middle of the grid
        """
        return self.find_middle_light()

    def part_two(self) -> str:
        """
        Return the co-ordinates of the light with a given ID

        This solution is really bad because it means we are re-calculating the
        same points and distances over and over again
        """
        example_reference_coordinates: dict = {
            1: helpers.Point(11, 20),
            2: helpers.Point(10, 22),
            3: helpers.Point(12, 20),
        }
        reference_coordinates: dict = {
            1: helpers.Point(47, 30),
            2: helpers.Point(29, 59),
            3: helpers.Point(56, 35),
        }

        # Make an alias so we can easily switch which inputs to use
        light_to_find: int = 2026
        refs_to_use: dict = reference_coordinates

        locations: set = self.find_possible_coordinates_of_id(light_to_find, refs_to_use)

        # If there is more than one possible location, try to find another light
        # whose coordinates we can use to narrow down the candidates
        while len(locations) > 1:

            for id_ in self.adj_list.keys():

                if id_ in refs_to_use:
                    continue

                # Is this light's coordinates known exactly?
                possible_locations: set = self.find_possible_coordinates_of_id(id_, refs_to_use)
                if len(possible_locations) == 1:
                    coords: tuple = next(iter(possible_locations))
                    refs_to_use[id_] = helpers.Point(coords[0], coords[1])

                    # Now that we have updated information, try to find our
                    # light again
                    # If there are multiple locations, keep searching for other
                    # lights
                    updated_locations = self.find_possible_coordinates_of_id(light_to_find, refs_to_use)
                    locations = locations & updated_locations
                    if len(locations) == 1:
                        break

        location: tuple = next(iter(locations))
        return f"{location[0]},{location[1]}"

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
