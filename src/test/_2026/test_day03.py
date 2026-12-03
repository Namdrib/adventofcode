import unittest
from pathlib import Path
from unittest.mock import patch

from src.main._2026.day03 import Day03 as Day


class TestDay03(unittest.TestCase):

    def setUp(self):
        self.my_dir: Path = Path(__file__).parent.resolve()

    def test_sample_input(self):
        solver = Day()
        with open(f"{self.my_dir}/day03_01.in") as f:
            with patch("sys.stdin", f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 1)
        self.assertEqual(solver.part_two(), 1)

    def test_sample_input2(self):
        solver = Day()
        with open(f"{self.my_dir}/day03_02.in") as f:
            with patch("sys.stdin", f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 1)

    def test_sample_input3(self):
        solver = Day()
        with open(f"{self.my_dir}/day03_03.in") as f:
            with patch("sys.stdin", f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 1)

    def test_sample_input4(self):
        solver = Day()
        with open(f"{self.my_dir}/day03_04.in") as f:
            with patch("sys.stdin", f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 1)

    def test_sample_input5(self):
        solver = Day()
        with open(f"{self.my_dir}/day03_05.in") as f:
            with patch("sys.stdin", f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 2)

    def test_sample_input6(self):
        solver = Day()
        with open(f"{self.my_dir}/day03_06.in") as f:
            with patch("sys.stdin", f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 2)

    def test_sample_input7(self):
        solver = Day()
        with open(f"{self.my_dir}/day03_07.in") as f:
            with patch("sys.stdin", f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 2)

    def test_sample_input8(self):
        solver = Day()
        with open(f"{self.my_dir}/day03_08.in") as f:
            with patch("sys.stdin", f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 2)

    def test_sample_input9(self):
        solver = Day()
        with open(f"{self.my_dir}/day03_09.in") as f:
            with patch("sys.stdin", f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 5)
        self.assertEqual(solver.part_two(), 6)

    def test_sample_input10(self):
        solver = Day()
        with open(f"{self.my_dir}/day03_10.in") as f:
            with patch("sys.stdin", f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 30)

    def test_sample_input11(self):
        solver = Day()
        with open(f"{self.my_dir}/day03_11.in") as f:
            with patch("sys.stdin", f):
                solver.read_input()

        self.assertEqual(solver.part_two(), 1)

    def test_sample_input12(self):
        solver = Day()
        with open(f"{self.my_dir}/day03_12.in") as f:
            with patch("sys.stdin", f):
                solver.read_input()

        self.assertEqual(solver.part_two(), 1)

    def test_sample_input13(self):
        solver = Day()
        with open(f"{self.my_dir}/day03_13.in") as f:
            with patch("sys.stdin", f):
                solver.read_input()

        self.assertEqual(solver.part_two(), 1)

    def test_sample_input14(self):
        solver = Day()
        with open(f"{self.my_dir}/day03_14.in") as f:
            with patch("sys.stdin", f):
                solver.read_input()

        self.assertEqual(solver.part_two(), 6)

    def test_sample_input15(self):
        solver = Day()
        with open(f"{self.my_dir}/day03_15.in") as f:
            with patch("sys.stdin", f):
                solver.read_input()

        self.assertEqual(solver.part_two(), 5)

    def test_sample_input16(self):
        solver = Day()
        with open(f"{self.my_dir}/day03_16.in") as f:
            with patch("sys.stdin", f):
                solver.read_input()

        self.assertEqual(solver.part_two(), 196)


if __name__ == "__main__":
    unittest.main()
