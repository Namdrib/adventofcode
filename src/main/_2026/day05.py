#!/usr/bin/python3
import math
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent.parent.parent))

from src.main.util import helpers


class Day05:
    """
    Solution for https://adventofcode.com/2026/day/5
    """

    def __init__(self) -> None:
        """
        Constructor
        """
        self.buttons: list = None

    def read_input(self) -> None:
        """
        Read input from stdin and parse it into a useful data structure
        In this case, there is one line which defines space-separated buttons.
        Each button is surrounded by [brackets]. The contents define what the
        button does.
        """
        raw_input = sys.stdin.read()
        self.buttons = raw_input.split()

    @staticmethod
    def press_button(button: str, value: int) -> int:
        """
        Press a button to update a given value. Returns the new value

        :param button: The button to press, including the [brackets] around it
        :type button: str
        :param value: The original value
        :type value: int
        :return: The new value after pressing the button
        :rtype: int
        """
        new_value: int = value

        # Multiply
        if "*" in button:
            multiplier: int = int(button[2:-1])
            new_value = value * multiplier

        # Divide
        elif "/" in button:
            divisor: int = int(button[2:-1])
            new_value = math.floor(value / divisor)

        # Replace
        elif "->" in button:
            dash_pos: int = button.index("-")
            old: str = button[1:dash_pos]
            new: str = button[dash_pos+2:-1]

            s: str = str(value)
            new_value = int(s.replace(old, new))

        # Convert to octal
        elif "oct" in button:
            new_value = int(oct(value)[2:])

        # Backspace
        elif "bksp" in button:
            new_value = math.floor(value/10)

        # Append
        else:
            a: int = int(button[1:-1])
            if value == 0:
                new_value = a
            else:
                new_value = value * 10 + a

        # print(f"{value}\t => {button=}\t => {new_value=}")
        return new_value

    @staticmethod
    def all_possible_button_outcomes(buttons: list, value: int, current_presses: int, max_presses: int, outcomes: set) -> set:

        outcomes.add(value)
        if current_presses == max_presses:
            return

        for button in buttons:
            new_value = Day05.press_button(button, value)
            Day05.all_possible_button_outcomes(buttons, new_value, current_presses + 1, 3, outcomes)

    def part_one(self) -> int:
        """
        Return the sum of all numbers reachable in at most 3 button presses
        """
        outcomes: set = set()
        self.all_possible_button_outcomes(self.buttons, 0, 0, 3, outcomes)
        return sum(outcomes)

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
    solver = Day05()
    solver.read_input()

    print(f"Part 1: {solver.part_one()}")
    print(f"Part 2: {solver.part_two()}")

if __name__ == "__main__":
    main()
