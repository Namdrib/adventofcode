#!/usr/bin/python3
from pathlib import Path
import sys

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

        self.path: str = 'roygbv'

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
        :return: The distance requried to travel from the current position to the next instance of the instruction
        :rtype: int
        """
        current_position %= len(self.path)

        target_pos = self.path.index(instruction)
        print(f"{current_position=}, index of {instruction}: {target_pos}")

        if target_pos == current_position:
            return len(self.path)

        if target_pos > current_position:
            return target_pos - current_position

        if target_pos < current_position:
            return (target_pos + len(self.path)) - current_position


    def part_one(self) -> int:
        """
        Return the distance the robot would travel by following the instructions
        """
        pos: int = 0
        for instruction in self.input:
            distance: int = self.move_to(pos, instruction)
            print(f"Moving {distance} from {pos} to the next {instruction}")
            pos += distance

        return pos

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
    solver = Day02()
    solver.read_input()
    print(solver.path)
    print(solver.input)

    print(f'Part 1: {solver.part_one()}')
    print(f'Part 2: {solver.part_two()}')

if __name__ == '__main__':
    main()
