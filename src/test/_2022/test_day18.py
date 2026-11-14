from pathlib import Path
import unittest
from unittest.mock import patch

from src.main._2022.day18 import Day18 as Day

class TestDay18(unittest.TestCase):

    def setUp(self):
        self.my_dir: Path = Path(__file__).parent.resolve()

    def test_sample_input(self):
        solver = Day()
        with open(f"{self.my_dir}/day18_01.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 10)

    def test_sample_input_2(self):
        solver = Day()
        with open(f"{self.my_dir}/day18_02.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 64)
        self.assertEqual(solver.part_two(), 58)

if __name__ == '__main__':
    unittest.main()
