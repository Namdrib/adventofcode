from pathlib import Path
import unittest
from unittest.mock import patch

from src.main._2022.day05 import Day05 as Day

class TestDay05(unittest.TestCase):

    def setUp(self):
        self.my_dir: Path = Path(__file__).parent.resolve()

    def test_sample_input(self):
        solver = Day()
        with open(f"{self.my_dir}/day05_01.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_one(), "CMZ")
        self.assertEqual(solver.part_two(), "MCD")

if __name__ == '__main__':
    unittest.main()
