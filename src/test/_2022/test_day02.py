from pathlib import Path
import unittest
from unittest.mock import patch

from src.main._2022 import day02
from src.main._2022.day02 import Day02 as Day

class TestDay02(unittest.TestCase):

    def setUp(self):
        self.my_dir: Path = Path(__file__).parent.resolve()

    def test_sample_input(self):
        solver = Day()
        with open(f"{self.my_dir}/day02_01.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_one(), 15)
        self.assertEqual(solver.part_two(), 12)

if __name__ == '__main__':
    unittest.main()
