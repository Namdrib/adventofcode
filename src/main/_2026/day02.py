#!/usr/bin/python3
import itertools
import sys
from collections import Counter
from pathlib import Path
from typing import Generator

sys.path.append(str(Path(__file__).resolve().parent.parent.parent.parent))

from src.main.util import helpers


class Day02:
    """
    Solution for https://adventofcode.com/2026/day/2
    """

    def __init__(self) -> None:
        """
        Constructor
        """
        self.input: list = None

        self.path: str = "roygbv"

    def read_input(self) -> None:
        """
        Read input from stdin and parse it into a useful data structure
        In this case, each line ...
        """
        raw_input = sys.stdin.read()
        self.input = raw_input.splitlines()[0]

    def move_to(self, current_position: int, instruction: str) -> int:
        """
        Return the distance required to travel along the path to the next
        instance of instruction. Assume the path wraps around indefinitely, and
        each item only comes up once in the path

        :param current_position: Where the robot is currently. May be greater than the length of the path
        :type current_position: int
        :param instruction: The next location to travel to - one char
        :type instruction: str
        :return: The distance required to travel from the current position to the next instance of the instruction
        :rtype: int
        """
        current_position %= len(self.path)

        target_pos = self.path.index(instruction)

        if target_pos == current_position:
            return len(self.path)

        if target_pos > current_position:
            return target_pos - current_position

        if target_pos < current_position:
            return (target_pos + len(self.path)) - current_position

    def calculate_distance_travelled_using_program(self, program: str):
        """
        Return the distance travelled by following a program, starting from
        position 0 on the path

        :param program: The program to execute. A series of characters in the
        path. They may repeat
        :type program: str
        :return: The distance that would be travelled by going to each character
        in the path
        :rtype: int
        """
        cumulative_distance: int = 0
        for instruction in program:
            distance: int = self.move_to(cumulative_distance, instruction)
            cumulative_distance += distance
        return cumulative_distance

    def generate_potential_programs(
        self, instruction_counter: Counter
    ) -> Generator[str, None, None]:
        """
        Generate every potential program, optimising for highest travel distance
        Used in part 2

        :param path_counter: A counter with each colour in the instructions, and
        how many times they appear
        :type path_counter: Counter
        :yield: A new program
        :rtype: Generator[str, None, None]
        """
        # Try every colour order
        for permutation in itertools.permutations(instruction_counter):
            # Create a program using every instance of that colour, in a row
            yield "".join(inst * instruction_counter[inst] for inst in permutation)

    def part_one(self) -> int:
        """
        Return the distance the robot would travel by following the instructions
        """
        return self.calculate_distance_travelled_using_program(self.input)

    def part_two(self) -> int:
        """
        Return the longest distance that can be travelled by re-arranging the
        instructions

        Some observations:
        1. The best way to gain distance is to have consecutive same
           instructions (e.g. r -> r -> r) since they will always cause a
           wrap-around
        2. The next best way to gain distance is to have the next instruction be
           a letter behind where we are (so we have to wrap back around)

        Follow-up observations:
        - Trying every permutation of the program will not scale well, and will
          often lead to suboptimal paths with no good way to prune the search
          space
          Grows in O(n!), where n is the length of the path
        - Instead, we can try every permutation of colour, as they should always
          be grouped together. This leverages observation 1
          Grows in O(m!), where m is the number of distinct colours
        - This saves having to come up with a NeatAlgorithm that leverages
          observation 2 to optimise the search space
        """
        path_counter: Counter = Counter(self.input)

        max_distance: int = 0
        for potential_program in self.generate_potential_programs(path_counter):

            distance = self.calculate_distance_travelled_using_program(
                potential_program
            )

            if distance > max_distance:
                max_distance = distance

        return max_distance


def main() -> None:
    """
    Main
    """
    solver = Day02()
    solver.read_input()

    print(f"Part 1: {solver.part_one()}")
    print(f"Part 2: {solver.part_two()}")


if __name__ == "__main__":
    main()
