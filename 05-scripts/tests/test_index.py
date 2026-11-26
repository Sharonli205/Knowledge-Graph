import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "05-scripts"))

import index  # noqa: E402

CARD = """---
title: "测试人物（Test Person）"
name_en: "Test Person"
type: "person"
sub_type: "designer"
sources:
  - citation: "《测试书》ch01"
    location: "第一节"
    doc_id: "ch01"
created: 2026-11-12
updated: [{date: 2026-11-12, note: 建卡}]
evidence_status: "source_backed"
confidence: "medium"
---
# 测试
"""


class IndexTests(unittest.TestCase):
    def test_index(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            card = root / "03-knowledge/units/person/test-person.md"
            card.parent.mkdir(parents=True)
            card.write_text(CARD, encoding="utf-8")
            index.main(["--root", str(root), "--quiet"])
            data = json.loads((root / "03-knowledge/units/_index.json").read_text(encoding="utf-8"))
            self.assertEqual(data["total"], 1)
            self.assertEqual(data["counts"]["person"], 1)


if __name__ == "__main__":
    unittest.main()
