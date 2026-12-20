import csv
from pathlib import Path
import unittest

from stackup import stack


class StackTests(unittest.TestCase):
    def setUp(self):
        with (Path(__file__).resolve().parents[1] / "assets/stack.csv").open() as f:
            self.rows = list(csv.DictReader(f))

    def test_signed_asymmetric(self):
        report = stack(self.rows, "0.50", "1.25")
        self.assertEqual([report[k] for k in ("min_mm", "nominal_mm", "max_mm")],
                         ["0.45", "0.80", "1.20"])
        self.assertTrue(report["outside_limits"])
        self.assertEqual(report["margin_mm"], {"lower": "-0.05", "upper": "0.05"})

    def test_boundary_and_unassessed(self):
        self.assertFalse(stack(self.rows, "0.45", "1.20")["outside_limits"])
        self.assertTrue(stack(self.rows, maximum="1.19")["outside_limits"])
        self.assertIsNone(stack(self.rows)["outside_limits"])

    def test_rejects_missing_and_inconsistent(self):
        for rows in ([], self.rows*2, [{}], [dict(self.rows[0], min_mm="NaN")],
                     [dict(self.rows[0], sign="")], [dict(self.rows[0], max_mm="1")]):
            with self.assertRaises(ValueError):
                stack(rows)
        with self.assertRaises(ValueError):
            stack(self.rows, 1, 0)


if __name__ == "__main__":
    unittest.main()
