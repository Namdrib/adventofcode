"""Run the C++ sample inputs with python3 -m unittest src.test.cpp_samples."""

from pathlib import Path
import subprocess
import unittest


ROOT = Path(__file__).resolve().parents[2]

# Only run listed inputs. Some samples are for one part only, e.g. 2020/day14_01
# would expand 34 floating bits if passed to the second part.
SAMPLES = {
    "_2020/day01_01": (514579, 241861950),
    "_2020/day02_01": (2, 1),
    "_2020/day03_01": (7, 336),
    "_2020/day04_01": (2, 2),
    "_2020/day06_01": (11, 6),
    "_2020/day07_01": (4, 32),
    "_2020/day07_02": (0, 126),
    "_2020/day08_01": (5, 8),
    "_2020/day10_01": (35, 8),
    "_2020/day10_02": (220, 19208),
    "_2020/day11_01": (37, 26),
    "_2020/day12_01": (25, 286),
    "_2020/day13_01": (295, 1068781),
    "_2020/day13_02": (0, 3417),
    "_2020/day13_03": (0, 754018),
    "_2020/day13_04": (0, 779210),
    "_2020/day13_05": (0, 1261476),
    "_2020/day13_06": (0, 1202161486),
    "_2020/day14_02": (51, 208),
    "_2020/day16_01": (71, 1),
    "_2020/day16_02": (0, 1),
    "_2021/day01_01": (7, 5),
    "_2021/day02_01": (150, 900),
    "_2021/day03_01": (198, 230),
    "_2021/day04_01": (4512, 1924),
    "_2021/day05_01": (5, 12),
    "_2021/day06_01": (5934, 26984457539),
    "_2021/day07_01": (37, 168),
    "_2021/day08_01": (26, 61229),
    "_2021/day08_02": (0, 5353),
    "_2021/day09_01": (15, 1134),
    "_2021/day10_01": (26397, 288957),
    "_2021/day11_01": (1656, 195),
    "_2021/day13_01": (17, ["#####", "#   #", "#   #", "#   #", "#####"]),
    "_2021/day14_01": (1588, 2188189693529),
    "_2021/day15_01": (40, 315),
}


def binary(sample: str) -> str:
    day = sample.rsplit("_", 1)[0]
    return f"src/test/{day}.bin"


class TestCppSamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        targets = sorted({binary(sample) for sample in SAMPLES})
        subprocess.run(["make", "-s", *targets], cwd=ROOT, check=True)

    def test_sample_inputs(self):
        for sample, (part_one, part_two) in SAMPLES.items():
            with self.subTest(sample=sample):
                path = ROOT / "src/test" / f"{sample}.in"
                result = subprocess.run(
                    [ROOT / binary(sample)],
                    input=path.read_text(encoding="utf-8"),
                    text=True,
                    stdout=subprocess.PIPE,
                    check=True,
                    timeout=10,
                )
                first, second = result.stdout.split("Part 2:")
                # 2021/day03 and day13 print diagnostics before the first answer.
                self.assertTrue(first.startswith("Part 1:"), first)
                answer = first[len("Part 1:"):].strip().splitlines()[-1]
                self.assertEqual(answer, str(part_one))
                if sample == "_2021/day13_01":
                    # Compare the folded paper between the fold log and final 0.
                    paper = second[second.index("#"):second.rindex("#") + 1]
                    self.assertEqual(paper.splitlines(), part_two)
                else:
                    self.assertEqual(second.strip(), str(part_two))
