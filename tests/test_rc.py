import unittest
from synthetic.generate import generate
from verification.rc import score

class TestRC(unittest.TestCase):
    def test_reference(self):
        for task in generate(20, 42):
            self.assertEqual(score(task, task["reference"]), 1.0)

    def test_invalid(self):
        task = next(generate(1, 42))
        self.assertEqual(score(task, {"r_ohm": -1, "c_f": 1e-9}), 0.0)

    def test_wrong_cutoff(self):
        task = next(generate(1, 42))
        self.assertEqual(score(task, {"r_ohm": task["reference"]["r_ohm"], "c_f": task["reference"]["c_f"] * 10}), 0.0)
