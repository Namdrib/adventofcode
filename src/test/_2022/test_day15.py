from pathlib import Path
import unittest
from unittest.mock import patch

from src.main._2022.day15 import Day15 as Day

class TestDay15(unittest.TestCase):

    def setUp(self):
        self.my_dir: Path = Path(__file__).parent.resolve()

    def test_sample_input(self):
        solver = Day(row_to_query=10, grid_bounds=20)
        with open(f"{self.my_dir}/day15_01.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 26)
        self.assertEqual(solver.part_two(), 56000011)

if __name__ == '__main__':
    unittest.main()
