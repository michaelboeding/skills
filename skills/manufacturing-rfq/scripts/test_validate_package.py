from pathlib import Path
from shutil import copy
from tempfile import TemporaryDirectory
import unittest

from validate_package import validate


class PackageTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)
        for filename in ("parts.csv", "attachments.csv"):
            copy(Path(__file__).resolve().parents[1] / "assets" / filename, self.path)
        self.step = self.path / "StudyTray-P1.step"
        self.step.write_text("fixture")
        self.manifest = self.path / "attachments.csv"

    def test_valid_draft_and_change(self):
        first = validate(self.path)
        self.assertEqual(list(first["files"]), [self.step.name])
        self.step.write_text("changed")
        self.assertNotEqual(first["files"], validate(self.path)["files"])

    def test_missing_empty_and_unlisted(self):
        self.step.unlink()
        with self.assertRaises(ValueError):
            validate(self.path)
        self.step.touch()
        with self.assertRaises(ValueError):
            validate(self.path)
        with (self.path / "parts.csv").open("a") as parts:
            parts.write("Cover,P2,1,print,PLA,,\n")
        self.step.write_text("fixture")
        with self.assertRaisesRegex(ValueError, "No attachment"):
            validate(self.path)

    def test_bad_revision_and_duplicate(self):
        text = self.manifest.read_text()
        for changed in [text.replace(",P1,", ",P2,"), text + text.splitlines()[1] + "\n"]:
            self.manifest.write_text(changed)
            with self.assertRaises(ValueError):
                validate(self.path)

    def test_unsafe_paths(self):
        text = self.manifest.read_text()
        for name in ("../drawing.step", "/etc/hosts", ".env", "dir/../test", r"C:\private\file"):
            self.manifest.write_text(text.replace(self.step.name, name))
            with self.assertRaisesRegex(ValueError, "relative path"):
                validate(self.path)

    def test_symlink(self):
        self.step.unlink()
        try:
            self.step.symlink_to(self.manifest)
        except OSError:
            self.skipTest("Symlinks unavailable")
        with self.assertRaisesRegex(ValueError, "Linked"):
            validate(self.path)


if __name__ == "__main__":
    unittest.main()
