from pathlib import Path
import unittest
from unittest.mock import patch

from src.main._2026.day02 import Day02 as Day

class TestDay02(unittest.TestCase):

    def setUp(self):
        self.my_dir: Path = Path(__file__).parent.resolve()

    def test_sample_input(self):
        solver = Day()
        with open(f"{self.my_dir}/day02_01.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 16)

    def test_sample_input2(self):
        solver = Day()
        with open(f"{self.my_dir}/day02_02.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 11)

    def test_sample_input3(self):
        solver = Day()
        with open(f"{self.my_dir}/day02_03.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 30)

    def test_sample_input4(self):
        solver = Day()
        with open(f"{self.my_dir}/day02_04.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 35)

    def test_sample_input5(self):
        solver = Day()
        with open(f"{self.my_dir}/day02_05.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_two(), 32)

    def test_sample_input6(self):
        solver = Day()
        with open(f"{self.my_dir}/day02_06.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_two(), 33)

    def test_sample_input7(self):
        solver = Day()
        with open(f"{self.my_dir}/day02_07.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_two(), 55)

    def test_sample_input8(self):
        solver = Day()
        with open(f"{self.my_dir}/day02_08.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_two(), 103)

if __name__ == '__main__':
    unittest.main()
