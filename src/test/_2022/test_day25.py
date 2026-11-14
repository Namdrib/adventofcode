from pathlib import Path
import unittest
from unittest.mock import patch

from src.main._2022.day25 import Day25 as Day

class TestDay25(unittest.TestCase):

    def setUp(self):
        self.my_dir: Path = Path(__file__).parent.resolve()

        self.dec_to_snafu_test_cases: dict = {
            1: "1",
            2: "2",
            3: "1=",
            4: "1-",
            5: "10",
            6: "11",
            7: "12",
            8: "2=",
            9: "2-",
            10: "20",
            15: "1=0",
            20: "1-0",
            2022: "1=11-2",
            12345: "1-0---0",
            314159265: "1121-1110-1=0",
        }

        self.snafu_to_dec_test_cases: dict = {
            "1=-0-2": 1747,
            "12111": 906,
            "2=0=": 198,
            "21": 11,
            "2=01": 201,
            "111": 31,
            "20012": 1257,
            "112": 32,
            "1=-1=": 353,
            "1-12": 107,
            "12": 7,
            "1=": 3,
            "122": 37,
        }

    def test_snafu_to_dec(self):
        for snafu, dec in self.snafu_to_dec_test_cases.items():
            with self.subTest(snafu=snafu):
                self.assertEqual(Day.snafu_to_dec(snafu), dec)

    def test_dec_to_snafu(self):
        for dec, snafu in self.dec_to_snafu_test_cases.items():
            with self.subTest(dec=dec):
                self.assertEqual(Day.dec_to_snafu(dec), snafu)

    def test_sample_input(self):
        solver = Day()
        with open(f"{self.my_dir}/day25_01.in") as f:
            with patch('sys.stdin', f):
                solver.read_input()

        self.assertEqual(solver.part_one(), "2=-1=0")
        # self.assertEqual(solver.part_two(), 1)

if __name__ == '__main__':
    unittest.main()
