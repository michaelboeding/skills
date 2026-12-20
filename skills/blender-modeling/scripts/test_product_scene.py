import json
from pathlib import Path
import unittest

from product_scene import expected, linear_rgb, outline, validate, verify


def example(name):
    return json.loads((Path(__file__).resolve().parents[1] / "assets" / (name+".json")).read_text())


class RecipeTests(unittest.TestCase):
    def test_example_outlines(self):
        data = example("field-dial")
        validate(data)
        for part in data["parts"]:
            points = outline(part)
            self.assertEqual(len(set(points)), len(points))
            for axis, size in zip(zip(*points), part["size_mm"]):
                self.assertAlmostEqual(max(axis) - min(axis), size)
            area2 = sum(x*y2 - x2*y for (x,y),(x2,y2) in zip(points, points[1:]+points[:1]))
            self.assertGreater(area2, 0)

    def test_bad_scale_and_translation(self):
        data = example("cad-import")
        validate(data)
        part = data["parts"][0]
        bounds, _ = expected(part)
        for wrong in ([v/10 for v in bounds], [v+4 for v in bounds]):
            with self.assertRaises(ValueError):
                verify([{"id": part["id"], "bounds_mm": wrong}], [part])
        verify([{"id": part["id"], "bounds_mm": bounds}], [part])

    def test_invalid_shape_and_duplicate(self):
        for edit in ({"radius_mm": 100}, {"edge_mm": 20}, {"id": "Cover"},
                     {"material": "Missing"}, {"center_mm": [0, 0, float("nan")]}):
            data = example("field-dial")
            data["parts"][0].update(edit)
            with self.assertRaises(ValueError):
                validate(data)

    def test_color_space(self):
        self.assertAlmostEqual(linear_rgb("#808080")[0], 0.2158605, places=6)


if __name__ == "__main__":
    unittest.main()
