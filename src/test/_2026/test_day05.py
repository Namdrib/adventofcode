import unittest
from pathlib import Path
from unittest.mock import patch

from src.main._2026.day05 import Day05 as Day


class TestDay05(unittest.TestCase):

    def setUp(self):
        self.my_dir: Path = Path(__file__).parent.resolve()

    def test_sample_input(self):
        solver = Day()
        with open(f"{self.my_dir}/day05_01.in") as f:
            with patch("sys.stdin", f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 4268)
        self.assertEqual(solver.part_two(), 35332647)

    def test_button_append(self):
        self.assertEqual(Day.press_button("[3]", 0), 3)
        self.assertEqual(Day.press_button("[3]", 3), 33)

        # For part 2
        self.assertEqual(Day.press_button("[5]", 1234, max_digits=4), 1234)

    def test_button_multiply(self):
        self.assertEqual(Day.press_button("[*11]", 0), 0)
        self.assertEqual(Day.press_button("[*11]", 123), 1353)

        # For part 2
        self.assertEqual(Day.press_button("[*2]", 4096, max_digits=4), 8192)
        self.assertEqual(Day.press_button("[*2]", 8192, max_digits=4), 8192)

    def test_button_divide(self):
        self.assertEqual(Day.press_button("[/7]", 118), 16)
        self.assertEqual(Day.press_button("[/7]", 16), 2)
        self.assertEqual(Day.press_button("[/7]", 2), 0)

    def test_button_replace(self):
        self.assertEqual(Day.press_button("[1->8]", 101), 808)
        self.assertEqual(Day.press_button("[0->8]", 0), 8)

    def test_button_oct(self):
        self.assertEqual(Day.press_button("[oct]", 123), 173)
        self.assertEqual(Day.press_button("[oct]", 173), 255)

    def test_button_backspace(self):
        self.assertEqual(Day.press_button("[bksp]", 26), 2)
        self.assertEqual(Day.press_button("[bksp]", 2), 0)


if __name__ == "__main__":
    unittest.main()
