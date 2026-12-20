"""Synthetic tray and Fusion inventory tests. CadQuery integration runs when installed."""
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace as Obj
import unittest

from TrayStudy.TrayStudy import build_cadquery, check_geometry, read_recipe
from FusionInspection.FusionInspection import inventory
from inspect_step import inspect_step

RECIPE = Path(__file__).resolve().parents[1] / "assets" / "tray.json"


class DesignTests(unittest.TestCase):
    def test_wrong_scale_and_volume(self):
        name, dims = read_recipe(RECIPE)
        self.assertEqual(name, "StudyTray-P1")
        for bounds, volume in [([0, 0, 0, 8, 4.8, 1.8], 17288), ([0, 0, 0, 80, 48, 18], 20)]:
            with self.assertRaises(ValueError):
                check_geometry(dims, bounds, volume)

    def test_invalid_recipe(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "recipe.json"
            source = json.loads(RECIPE.read_text())
            for change in ({"units": "in"}, {"part": "../test"}, {"parameters": {}},
                           {"parameters": dict(source["parameters"], wallSize=24)},
                           {"parameters": dict(source["parameters"], baseSize=True)}):
                path.write_text(json.dumps(dict(source, **change)))
                with self.assertRaises(ValueError):
                    read_recipe(path)

    def test_proxy_and_root_in_mm(self):
        box = Obj(minPoint=Obj(asArray=lambda: (-1, 0, 1)), maxPoint=Obj(asArray=lambda: (2, 3, 4)))
        body = Obj(name="trial", isSolid=True, isVisible=False, preciseBoundingBox=box, volume=1.25)
        occ = Obj(fullPathName="Panel:2", bRepBodies=[body])
        root = Obj(bRepBodies=[body], allOccurrences=[occ])
        timeline = Obj(count=1, item=lambda i: Obj(healthState=1, name="Blend", errorOrWarningMessage="Check radius"))
        report = inventory(Obj(rootComponent=root, timeline=timeline, userParameters=[]), "Mock")
        self.assertEqual(report["solid_count"], 2)
        self.assertEqual(report["bodies"][1]["bounds_mm"], [-10, 0, 10, 20, 30, 40])
        self.assertEqual(report["bodies"][1]["volume_mm3"], 1250)
        self.assertEqual(report["timeline_exceptions"][0]["state"], "warning")

    @unittest.skipUnless(importlib.util.find_spec("cadquery"), "CadQuery unavailable")
    def test_real_step_round_trip(self):
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "study"
            build_cadquery(RECIPE, out)
            step = inspect_step(out / "StudyTray-P1.step")
            self.assertEqual(step["solid_count"], 1)
            self.assertTrue(step["solids"][0]["valid"])
            self.assertAlmostEqual(step["solids"][0]["volume_mm3"], 17288)
            self.assertGreater((out / "StudyTray-P1.stl").stat().st_size, 80)
            with self.assertRaises(FileExistsError):
                build_cadquery(RECIPE, out)


if __name__ == "__main__":
    unittest.main()
