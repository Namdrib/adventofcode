#!/usr/bin/python3
import math
import sys
from collections import namedtuple
from pathlib import Path
from queue import Queue

sys.path.append(str(Path(__file__).resolve().parent.parent.parent.parent))

from src.main.util import helpers

NumberSequence: namedtuple = namedtuple("NumberSequence", ["value", "presses"])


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
    def run_operation(button: str, value: int) -> int:
        """
        Apply the operation of a button. Return the new value. Does not care
        about result length

        :param button: The button to press, including the [brackets] around it
        :type button: str
        :param value: The original value
        :type value: int
        :return: The new value after applying the operation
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
            new: str = button[dash_pos + 2 : -1]

            s: str = str(value)
            new_value = int(s.replace(old, new))

        # Convert to octal
        elif "oct" in button:
            new_value = int(oct(value)[2:])

        # Backspace
        elif "bksp" in button:
            new_value = math.floor(value / 10)

        # Append
        else:
            a: int = int(button[1:-1])
            if value == 0:
                new_value = a
            else:
                new_value = value * 10 + a

        return new_value

    @staticmethod
    def press_button(button: str, value: int, max_digits: int = 0) -> int:
        """
        Return the new value after pressing a button. If the length of the new
        value would exceed max_digits digits, return the original value

        :param button: The button to press, including the [brackets] around it
        :type button: str
        :param value: The original value
        :type value: int
        :param max_digits: If non-zero, the maximum length of the new value,
        defaults to 0.
        :type max_digits: int, optional
        :return: The value after pressing the button
        :rtype: int
        """
        new_value: int = Day05.run_operation(button, value)
        if max_digits and len(str(new_value)) > max_digits:
            return value
        return new_value

    @staticmethod
    def find_all_reachable_numbers(
        buttons: list, max_presses: int, max_digits: int = 4
    ) -> set:
        """
        Return the set of all reachable numbers by pressing buttons on the
        microwave. If max_presses is non-zero, limit to that number of presses.

        :param buttons: The available buttons to press
        :type buttons: list
        :param max_presses: The max number of times buttons should be pressed.
        If zero, no limit is applied
        :type max_presses: int
        :return: Only the set of reachable numbers. No paths are returned.
        :rtype: set
        """
        starting_value: int = 0
        reachable_numbers: set = {starting_value}

        # The numbers to try pressing buttons on
        # The presses is only used to track the number of presses so far
        # Also potentially useful for debugging information, but the puzzle
        # output doesn't need the actual button presses
        fringe: Queue = Queue()
        fringe.put(NumberSequence(starting_value, []))

        # Keep track of which numbers we've already tried all the buttons for so
        # we can prune the search space (avoid traversing known paths)
        seen: set = set()

        while not fringe.empty():
            next_value = fringe.get()
            # For part 1, the number of presses is limited
            if max_presses and len(next_value.presses) >= max_presses:
                continue
            # Avoid loops
            if next_value.value in seen:
                continue

            # Press all buttons for this value
            for button in buttons:
                new_value = Day05.press_button(button, next_value.value, max_digits)
                reachable_numbers.add(new_value)

                new_list = list(next_value.presses)
                new_list.append(button)
                next_ = NumberSequence(new_value, new_list)
                fringe.put(next_)

            seen.add(next_value.value)

        return reachable_numbers

    def part_one(self) -> int:
        """
        Return the sum of all numbers reachable in at most 3 button presses
        """
        reachable_numbers: set = self.find_all_reachable_numbers(self.buttons, 3)
        return sum(reachable_numbers)

    def part_two(self) -> int:
        """
        Return the sum of all numbers reachable in any number of presses given
        the constraint that the value can be at most 4 digits long
        """
        reachable_numbers: set = self.find_all_reachable_numbers(self.buttons, 0)
        return sum(reachable_numbers)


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
