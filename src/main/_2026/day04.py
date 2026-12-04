#!/usr/bin/python3
import sys
from itertools import batched
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent.parent.parent))

from src.main.util import helpers


class Day04:
    """
    Solution for https://adventofcode.com/2026/day/4
    """

    def __init__(self) -> None:
        """
        Constructor
        """
        self.input: list = None
        self.barcodes: list = None

    def read_input(self) -> None:
        """
        Read input from stdin and parse it into a useful data structure
        In this case, each line ...
        """
        raw_input = sys.stdin.read()
        self.input = raw_input.splitlines()

        self.barcodes = list(self.input)

    def column_is_satisfied_by_one_colour(self, batches: list, column: int) -> bool:
        """
        Return whether a given column in a batch is satisfiable by one colour

        :param batches: A 2D grid of strings
        :type batches: list
        :param column: The column of batches to inspect
        :type column: int
        :return: True if one colour is able to fill an entire column
        :rtype: bool
        """
        used_colours: set = set(row[column] for row in batches)
        used_colours -= set("?")
        return len(used_colours) <= 1

    def get_min_instruction_size_for_barcode(self, barcode: str) -> int:
        """
        Return the minimum size of instructions required to re-create a barcode

        :param barcode: The barcode to re-create
        :type barcode: str
        :return: The number of instructions required to re-create the barcode
        :rtype: int
        """
        # Best case, instruction size is the number of distinct colours used
        # Worse case, instruction size is the same as the barcode
        known_colours: set = set(barcode) - set("?")
        min_length: int = max(1, len(known_colours))
        for size in range(min_length, len(barcode) + 1):
            # Any incomplete rows will be filled with question marks to make the
            # grid even
            # Check to see if all rows are compatible with each other

            # For example, the barcode "?rv" can be broken up into batches of
            # size 1, 2, and 3:

            # Not compatible: The first column contains more than one colour
            # size_1 = [
            #   "?",
            #   "r",
            #   "v",
            # ]

            # Compatible: The first column is either all ? or v, and the second
            # column is either all r or ?
            # size_2 = [
            #   "?r",
            #   "v?"
            # ]

            # Compatible: Each column only contains the colour in the first row
            # size_3 = [
            #   "?rv"
            # ]

            # Break the barcode up into chunks of size N
            # The last chunk may be smaller than N
            # Converting to a string makes it easier to pad in the next step
            batches = list("".join(x) for x in batched(barcode, size))

            # Pad out the last row with question marks
            length_diff: int = len(batches[0]) - len(batches[-1])
            batches[-1] += "?" * length_diff

            # An instruction set is compatible if, for each column c, every
            # character in c can be satisfied by one colour
            all_columns_compatible: bool = all(
                self.column_is_satisfied_by_one_colour(batches, column)
                for column in range(len(batches[0]))
            )

            # If all columns are compatible, use these instructions
            if all_columns_compatible:
                return size

        return len(barcode)

    def part_one(self) -> int:
        """
        Return the total number of required instructions needed to print each of
        the new barcodes
        """
        num_instructions: int = 0

        for barcode in self.barcodes:
            num_instructions += self.get_min_instruction_size_for_barcode(barcode)
        return num_instructions

    def part_two(self) -> int:
        """
        Return the total number of required instructions needed to print the
        input as a single long barcode
        """
        long_barcode = "".join(self.input)
        return self.get_min_instruction_size_for_barcode(long_barcode)


def main() -> None:
    """
    Main
    """
    solver = Day04()
    solver.read_input()

    print(f"Part 1: {solver.part_one()}")
    print(f"Part 2: {solver.part_two()}")


if __name__ == "__main__":
    main()
