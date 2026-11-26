import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "05-scripts"))

import graph  # noqa: E402


class GraphTests(unittest.TestCase):
    def make_root(self, reviewed):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        (root / "03-knowledge/units").mkdir(parents=True)
        (root / "03-knowledge/evidence").mkdir(parents=True)
        (root / "03-knowledge/units/_index.json").write_text(json.dumps({
            "units": [{"path": "person/a.md", "title": "A", "type": "person"},
                      {"path": "work/b.md", "title": "B", "type": "work"}]
        }), encoding="utf-8")
        rel = {"rel_id": "r1", "predicate": "created_by", "source": "work/b", "target": "person/a", "evidence": "x", "verdict": "supported" if reviewed else "pending", "reviewed": reviewed}
        (root / "03-knowledge/evidence/_relation_reviews.jsonl").write_text(json.dumps(rel) + "\n", encoding="utf-8")
        return root

    def test_pending(self):
        root = self.make_root(False)
        graph.main(["--root", str(root), "--quiet"])
        data = json.loads((root / "03-knowledge/graph.json").read_text(encoding="utf-8"))
        self.assertEqual(data["pending_relations"], 1)
        self.assertEqual(len(data["links"]), 0)

    def test_supported(self):
        root = self.make_root(True)
        graph.main(["--root", str(root), "--quiet"])
        data = json.loads((root / "03-knowledge/graph.json").read_text(encoding="utf-8"))
        self.assertEqual(data["pending_relations"], 0)
        self.assertEqual(len(data["links"]), 1)


if __name__ == "__main__":
    unittest.main()
