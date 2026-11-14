#!/usr/bin/python3
import sys

class Day25:
    """
    Solution for https://adventofcode.com/2022/day/25
    """

    def __init__(self) -> None:
        """
        Constructor
        """
        self.input: list = None

        self.snafu_list: list = []

    def read_input(self) -> None:
        """
        Read input from stdin and parse it into a useful data structure
        In this case, each line is a string representing a number in SNAFU, a
        balanced base 5 numeral system. Rather than being 0-4, the digits are =,
        -, 0, 1, and 2, representing the range [-2, 2].
        """
        raw_input = sys.stdin.read()
        self.input = raw_input.splitlines()

        self.snafu_list: list = []
        for item in self.input:
            self.snafu_list.append(item)

    @staticmethod
    def snafu_char_to_dec(s: str) -> int:
        """
        Helper method to convert a single SNAFU char to its decimal representation

        :param s: A single SNAFU char (=-012)
        :type s: str
        :return: The decimal representation of the input
        :rtype: int
        """
        if s == "-":
            return -1
        if s == "=":
            return -2
        return int(s)

    @staticmethod
    def dec_to_snafu_char(n: int) -> str:
        """
        Helper method to convert a single decimal value to its SNAFU representation

        :param s: A single decimal digit in the range [-2, -1, 0, 1, 2]
        :type s: str
        :return: The SNAFU representation of the input
        :rtype: int
        """
        if n == -2:
            return "="
        if n == -1:
            return "-"
        if n >= 0:
            return str(n)

    @staticmethod
    def snafu_to_dec(s: str) -> int:
        """
        A helper method to convert a SNAFU string to decimal

        :param s: _description_
        :type s: str
        :return: _description_
        :rtype: int
        """
        out: int = 0

        for n, char in enumerate(s):
            out += pow(5, len(s) - n - 1) * Day25.snafu_char_to_dec(char)
        return out

    @staticmethod
    def dec_to_snafu(n: int) -> str:
        """
        A helper method to convert a decimal number to a SNAFU string

        :param n: The decimal number to convert
        :type n: int
        :return: The resulting string, in SNAFU
        :rtype: str
        """
        out: str = ""

        while n != 0:
            old_n = n
            n, remainder = divmod(n, 5)
            if remainder > 2:
                remainder -= 5
                # Carry the 5
                n += 1

            out += Day25.dec_to_snafu_char(remainder)

        return "".join(reversed(out))

    def part_one(self) -> int:
        """
        Return the SNAFU representation of the sum of all the SNAFU numbers in
        the input
        """
        sum_dec: int = 0

        for snafu in self.snafu_list:
            sum_dec += Day25.snafu_to_dec(snafu)

        snafu_of_sum = Day25.dec_to_snafu(sum_dec)
        return snafu_of_sum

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
    solver = Day25()
    solver.read_input()

    print(f'Part 1: {solver.part_one()}')
    print(f'Part 2: {solver.part_two()}')

if __name__ == '__main__':
    main()
