from pathlib import Path
import unittest
from unittest.mock import patch

from src.main._2022.day23 import Day23 as Day

class TestDay23(unittest.TestCase):

    def setUp(self):
        self.my_dir: Path = Path(__file__).parent.resolve()

    def test_sample_input(self):
        solver = Day()
        with open(f"{self.my_dir}/day23_02.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        # Both parts 1 and 2 are answered by calling part_one()
        # ans[0] is the answer for part 2, ans[1] is for part 2
        # part_two() is just a stub that returns 0
        self.assertEqual(solver.part_one(), (110, 20))
        self.assertEqual(solver.part_two(), 0)

if __name__ == '__main__':
    unittest.main()
