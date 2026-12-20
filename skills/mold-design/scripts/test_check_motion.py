import json
from pathlib import Path
import unittest

from check_motion import check


class MotionTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((Path(__file__).resolve().parents[1] / "assets/cycle.json").read_text())

    def test_projected_clearance(self):
        result = check(self.plan)
        self.assertEqual(result["slides"][0]["margin_mm"], 1)
        self.assertEqual(result["problems"], [])
        self.plan["slides"][0]["travel_mm"] = [2, 10, 0]
        self.assertTrue(check(self.plan)["problems"])

    def test_interlocks(self):
        seq = self.plan["sequence"]
        seq[0], seq[1] = seq[1], seq[0]
        self.assertTrue(check(self.plan)["problems"])
        self.plan["slides"][0]["clear_before"] = "eject"
        self.assertFalse(check(self.plan)["problems"])
        seq[3], seq[4] = seq[4], seq[3]
        self.assertTrue(check(self.plan)["problems"])

    def test_invalid_plan(self):
        self.plan["sequence"].pop()
        with self.assertRaises(ValueError):
            check(self.plan)
        self.plan["slides"][0]["release_axis"] = [0, 0, 0]
        with self.assertRaisesRegex(ValueError, "nonzero"):
            check(self.plan)

    def test_straight_pull(self):
        plan = dict(self.plan, slides=[], sequence=["open", "eject", "return_ejectors", "close"])
        self.assertEqual(check(plan)["problems"], [])


if __name__ == "__main__":
    unittest.main()
