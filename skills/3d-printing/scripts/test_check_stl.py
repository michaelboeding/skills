from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

try:
    import trimesh
    from check_stl import inspect_mesh, inspect_stl
except ModuleNotFoundError as exc:
    if exc.name not in ("trimesh", "numpy"):
        raise
    trimesh = None


@unittest.skipIf(trimesh is None, "trimesh or NumPy unavailable")
class MeshTests(unittest.TestCase):
    def setUp(self):
        self.size = [8, 6, 4]
        self.box = trimesh.creation.box(extents=self.size)

    def test_binary_round_trip_and_scale(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "box.stl"
            self.box.export(str(path))
            self.assertEqual(inspect_stl(path, self.size, 0.001)["problems"], [])
            self.assertIn("within_size_tolerance", inspect_stl(path, [80, 60, 40], 0.1)["problems"])

    def test_reversed_and_open(self):
        self.box.invert()
        self.assertIn("signed_volume_mm3", inspect_mesh(self.box, self.size, 0)["problems"])
        self.box.update_faces(list(range(11)))
        self.assertEqual(inspect_mesh(self.box, self.size, 0)["checks"]["boundary_edges"], 3)

    def test_duplicate_and_separate(self):
        other = self.box.copy().apply_translation([12, 0, 0])
        self.assertIn("shells", inspect_mesh(self.box + other, [20, 6, 4], 0)["problems"])
        self.assertIn("duplicate_faces", inspect_mesh(self.box + self.box, self.size, 0)["problems"])

    def test_invalid_limit(self):
        with self.assertRaises(ValueError):
            inspect_mesh(self.box, self.size, float("nan"))


if __name__ == "__main__":
    unittest.main()
