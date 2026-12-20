import json
from pathlib import Path
import unittest

from fit_envelopes import check


class FitTests(unittest.TestCase):
    def setUp(self):
        self.input = json.loads((Path(__file__).resolve().parents[1] / "assets/envelopes.json").read_text())

    def test_least_margin_is_at_lid(self):
        face = check(self.input)["faces"][0]
        self.assertEqual((face["face"], face["margin_mm"], face["below_limit"]), ("+Z", 0.1, False))

    def test_intrusion_and_equal_limit(self):
        self.input["items"][0]["extent_min"] = [1, 3, 5]
        faces = check(self.input)["faces"]
        self.assertEqual(faces[0]["face"], "-X")
        self.assertEqual(faces[0]["gap_mm"], -1)
        self.assertTrue(faces[0]["below_limit"])
        self.assertFalse(faces[1]["below_limit"])

    def test_bad_inputs(self):
        for edit in ({"units": "in"}, {"inside_min": [0, 0, 23]}, {"inside_min": [0, 0]},
                     {"items": self.input["items"] * 2}, {"inside_max": [0, 2, float("nan")]}):
            with self.assertRaises(ValueError):
                check(dict(self.input, **edit))


if __name__ == "__main__":
    unittest.main()
