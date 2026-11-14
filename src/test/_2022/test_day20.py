from pathlib import Path
import unittest
from unittest.mock import patch

from src.main._2022.day20 import Day20 as Day

class TestDay20(unittest.TestCase):

    def setUp(self):
        self.my_dir: Path = Path(__file__).parent.resolve()

    def test_sample_input(self):
        solver = Day()
        with open(f"{self.my_dir}/day20_01.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 3)
        self.assertEqual(solver.part_two(), 1623178306)

if __name__ == '__main__':
    unittest.main()
