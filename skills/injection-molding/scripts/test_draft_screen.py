import importlib.util
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from draft_screen import angle, offset, screen, validate_limit


class DraftTests(unittest.TestCase):
    def test_direction_and_axis_normalization(self):
        self.assertAlmostEqual(angle((0, 1, 1), (0, 0, 4)), 45)
        self.assertAlmostEqual(angle((0, 1, 1), (0, 0, -2)), -45)
        self.assertEqual(angle((1, 0, 0), (0, 0, 1)), 0)

    def test_shift_on_one_side(self):
        self.assertAlmostEqual(offset(10, 0, 45), 10)
        self.assertAlmostEqual(offset(10, 45, 0), -10)

    def test_invalid_arguments(self):
        with self.assertRaises(ValueError):
            angle((0, 0, 0), (0, 0, 1))
        with self.assertRaises(ValueError):
            offset(0, 0, 1)
        with self.assertRaises(ValueError):
            validate_limit(float("nan"))

    @unittest.skipUnless(importlib.util.find_spec("cadquery"), "CadQuery unavailable")
    def test_step_and_curved_face(self):
        import cadquery as cq
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "block.step"
            block = cq.Workplane("XY").box(10, 15, 4).faces(">Z").workplane().hole(2)
            cq.exporters.export(block, str(path))
            report = screen(path, (0, 0, 1), 1)
            self.assertEqual(report["counts"], {"below": 4, "at_or_above": 2, "unassessed": 1})
            cq.exporters.export(block.union(block.translate((20, 0, 0))), str(path))
            with self.assertRaises(ValueError):
                screen(path, (0, 0, 1), 1)


if __name__ == "__main__":
    unittest.main()
