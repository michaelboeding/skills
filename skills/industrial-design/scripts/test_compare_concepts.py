import json
from pathlib import Path
import unittest

from compare_concepts import compare


class ComparisonTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).resolve().parents[1] / "assets/concepts.json").read_text())
        self.first, self.second = self.data["concepts"]
        self.key = self.data["requirements"][0]

    def test_open_and_failed_cannot_win(self):
        self.assertEqual(compare(self.data)["leading_ids"], [self.first["id"]])
        self.first["checks"][self.key]["state"] = "fail"
        self.assertEqual(compare(self.data)["leading_ids"], [])

    def test_changed_priority_and_tie(self):
        self.second["checks"][self.key] = {"state": "pass", "basis": "Test sample 93 mm"}
        self.assertEqual(len(compare(self.data)["leading_ids"]), 2)
        self.data["weights"]["Low profile"] = 4
        self.assertEqual(compare(self.data)["leading_ids"], [self.second["id"]])

    def test_missing_score_or_evidence(self):
        self.first["ratings"]["Low profile"]["score"] = None
        self.assertEqual(compare(self.data)["leading_ids"], [])
        self.first["checks"][self.key]["basis"] = ""
        with self.assertRaises(ValueError):
            compare(self.data)

    def test_unmatched_criteria(self):
        self.second["ratings"].pop("Low profile")
        with self.assertRaises(ValueError):
            compare(self.data)


if __name__ == "__main__":
    unittest.main()
