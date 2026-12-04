#!/usr/bin/python3
from collections import namedtuple
import math
from queue import PriorityQueue
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent.parent.parent))

from src.main.util import helpers


BarcodeMatch: namedtuple = namedtuple("BarcodeMatch", ["length", "misses", "instruction"])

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

        self.colours: str = "roygbv"

    def read_input(self) -> None:
        """
        Read input from stdin and parse it into a useful data structure
        In this case, each line ...
        """
        raw_input = sys.stdin.read()
        self.input = raw_input.splitlines()

        self.barcodes = list(self.input)

    def generate_new_barcode(self, instructions: str, target_length: int):
        # Print the new barcode from the given instructions
        num_repeats: int = math.ceil(target_length / len(instructions))
        new_barcode: str = instructions * num_repeats

        # Truncate it to the right length
        return new_barcode[0:target_length]

    def partial_instruction_matches_barcode(self, barcode: str, partial_instruction: str) -> float:
        """
        Return how close of a match the partial instruction would be for the
        barcode. 0 is perfect match. Higher numbers are more wrong

        :param barcode: The original barcode we are trying to match
        :type barcode: str
        :param partial_instruction: The partial instruction to generate a new
        barcode from
        :type partial_instruction: str
        :return: The number of mismatching characters between the original and
        new barcodes
        :rtype: int
        """
        # print(f"Trying to create {barcode} with {partial_instruction}")
        new_barcode: str = self.generate_new_barcode(partial_instruction, len(barcode))

        # print(f"Comparing {barcode=}, {new_barcode=}")

        misses: int = 0
        for new, orig in zip(new_barcode, barcode):
            if orig not in [new, '?']:
                misses += 1

        return misses

    def generate_minimum_instruction_for_barcode(self, barcode: str):
        # Limit the search space to colours known to be in the original barcode
        potential_colours: set = set(barcode) & set(self.colours)

        if set(barcode) == set("?"):
            return BarcodeMatch(1, 0, "r")

        # Since we want the minimum length required, start from the smallest
        # length and build up until we find instructions that match the barcode
        fringe: PriorityQueue = PriorityQueue()
        for colour in potential_colours:
            misses: int = self.partial_instruction_matches_barcode(barcode, colour)
            candidate = BarcodeMatch(len(colour), misses, colour)
            fringe.put(candidate)

        while not fringe.empty():
            # Get the partial instruction that has been the closest match so far
            current = fringe.get()

            if current.misses == 0:
                return current

            # Hopefully this never happens
            if current.length > len(barcode):
                continue

            for colour in potential_colours:
                new_ins: str = current.instruction + colour
                misses: int = self.partial_instruction_matches_barcode(barcode, new_ins)

                candidate = BarcodeMatch(len(new_ins), misses, new_ins)
                fringe.put(candidate)

        # This should only be reached if the barcode was all question marks
        return BarcodeMatch(1, 0, 'r')

    def part_one(self) -> int:
        """
        Return the total number of required instructions needed to print the new
        barcodes
        """
        new_barcodes: list = []

        for barcode in self.barcodes:
            new_barcode = self.generate_minimum_instruction_for_barcode(barcode)
            print(new_barcode)
            new_barcodes.append(new_barcode)

        return sum(x.length for x in new_barcodes)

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
    solver = Day04()
    solver.read_input()

    print(f"Part 1: {solver.part_one()}")
    print(f"Part 2: {solver.part_two()}")

if __name__ == "__main__":
    main()
