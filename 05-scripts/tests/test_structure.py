import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "05-scripts"))

import structure_build  # noqa: E402


class StructureTests(unittest.TestCase):
    def test_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            topic = root / "03-knowledge/structure/topics/t.md"
            topic.parent.mkdir(parents=True)
            topic.write_text("# 测试主题\n", encoding="utf-8")
            structure_build.main(["--root", str(root), "--quiet"])
            data = json.loads((root / "03-knowledge/structure/_index.json").read_text(encoding="utf-8"))
            self.assertEqual(data["layers"]["topics"]["count"], 1)
            self.assertEqual(data["layers"]["themes"]["count"], 0)


if __name__ == "__main__":
    unittest.main()
