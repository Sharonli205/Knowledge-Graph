import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "05-scripts"))

from validate import parse_frontmatter  # noqa: E402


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
updated:
  - date: 2026-11-12
    note: 建卡
aliases: ["TP"]
status: active
evidence_status: "source_backed"
confidence: "medium"
---
# 测试
"""


class ValidateTests(unittest.TestCase):
    def test_frontmatter(self):
        fm, err = parse_frontmatter(CARD)
        self.assertIsNone(err)
        self.assertEqual(fm["type"], "person")
        self.assertEqual(fm["sub_type"], "designer")
        self.assertEqual(fm["sources"][0]["doc_id"], "ch01")
        self.assertEqual(fm["aliases"], ["TP"])


if __name__ == "__main__":
    unittest.main()
