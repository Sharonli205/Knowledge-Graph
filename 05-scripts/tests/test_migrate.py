import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "05-scripts"))

from migrate_types import classify  # noqa: E402


class MigrateTests(unittest.TestCase):
    def test_direct(self):
        self.assertEqual(classify("person", "designer")[0], "person")
        self.assertEqual(classify("institution", "museum")[0], "institution")

    def test_splits(self):
        self.assertEqual(classify("work", "building")[0], "building")
        self.assertEqual(classify("place", "polity")[0], "political_entity")
        self.assertEqual(classify("place", "cultural_region")[0], "civilization")
        self.assertEqual(classify("term", "style")[0], "culture")
        self.assertEqual(classify("term", "concept")[0], "concept")
        self.assertEqual(classify("publication", "manuscript")[0], "archive")


if __name__ == "__main__":
    unittest.main()
