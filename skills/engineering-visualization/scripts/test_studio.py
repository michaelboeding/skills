import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from encode import preflight, verify
from studio import frame_size, validate


def example(name):
    return json.loads((Path(__file__).resolve().parents[1] / "assets" / (name+".json")).read_text())


class StudioTests(unittest.TestCase):
    def test_examples_and_camera(self):
        for name in ("hero", "turntable", "exploded"):
            shot = example(name)
            validate(shot)
            width = frame_size([0, 0, 0], [80, 60, 40], shot)
            self.assertGreater(width, 80)
        vertical = dict(example("turntable"), width=720, height=1280)
        self.assertGreater(frame_size([0, 0, 0], [80, 60, 40], vertical) * 720/1280, 100)

    def test_invalid_shot(self):
        for change in ({"width": 301}, {"subjects": ["a", "a"]}, {"mm_per_unit": 0},
                       {"frames": 0}, {"kind": "still"}, {"offsets_mm": {"Other": [0, 0, 2]}}):
            with self.assertRaises(ValueError):
                validate(dict(example("turntable"), **change))

    def test_missing_and_unknown_motion(self):
        for delta in ({}, {"Grip": [0, 0, 0]}, {"Missing": [0, 0, 2]}, {"Grip": [0, 0]}):
            with self.assertRaises(ValueError):
                validate(dict(example("exploded"), offsets_mm=delta))

    def test_incomplete_sequence(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "shot.json").write_text(json.dumps({"shot": example("turntable"), "frames_rendered": 96}))
            with self.assertRaisesRegex(ValueError, "Missing"):
                preflight(folder)

    def test_stream_checks(self):
        shot = example("turntable")
        stream = dict(codec_name="h264", pix_fmt="yuv420p", nb_read_frames="96", duration="4",
                      avg_frame_rate="24/1", width=900, height=720)
        verify(stream, shot)
        for edit in ({"duration": "3.5"}, {"nb_read_frames": "95"}, {"avg_frame_rate": "30/1"}):
            with self.assertRaises(ValueError):
                verify(dict(stream, **edit), shot)


if __name__ == "__main__":
    unittest.main()
