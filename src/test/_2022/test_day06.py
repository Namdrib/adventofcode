from pathlib import Path
import unittest
from unittest.mock import patch

from src.main._2022.day06 import Day06 as Day

class TestDay06(unittest.TestCase):

    def setUp(self):
        self.my_dir: Path = Path(__file__).parent.resolve()

    def test_sample_input(self):
        solver = Day()
        with open(f"{self.my_dir}/day06_01.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 7)
        self.assertEqual(solver.part_two(), 19)

    def test_sample_input_2(self):
        solver = Day()
        with open(f"{self.my_dir}/day06_02.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 5)
        self.assertEqual(solver.part_two(), 23)

    def test_sample_input_3(self):
        solver = Day()
        with open(f"{self.my_dir}/day06_03.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 6)
        self.assertEqual(solver.part_two(), 23)

    def test_sample_input_4(self):
        solver = Day()
        with open(f"{self.my_dir}/day06_04.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 10)
        self.assertEqual(solver.part_two(), 29)

    def test_sample_input_5(self):
        solver = Day()
        with open(f"{self.my_dir}/day06_05.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 11)
        self.assertEqual(solver.part_two(), 26)

if __name__ == '__main__':
    unittest.main()
