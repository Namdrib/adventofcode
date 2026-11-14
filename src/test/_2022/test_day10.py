from pathlib import Path
import unittest
from unittest.mock import patch

from src.main._2022.day10 import Day10 as Day

class TestDay10(unittest.TestCase):

    def setUp(self):
        self.my_dir: Path = Path(__file__).parent.resolve()

    def test_sample_input(self):
        solver = Day()
        with open(f"{self.my_dir}/day10_02.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 13140)
        # self.assertEqual(solver.part_two(), "RGZEHURK")

if __name__ == '__main__':
    unittest.main()
