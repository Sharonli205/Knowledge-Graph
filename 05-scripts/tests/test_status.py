import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "05-scripts"))

from status import derive  # noqa: E402

HEADER = "| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |\n|---|---|---|---|---|---|---|---|---|\n"
ROW = "| evd-x-001 | units/person/x | 摘要 | ch01 | L1 | 转述：测试 | source_claim | book_a | — |\n"


class StatusTests(unittest.TestCase):
    def write(self, text):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        p = Path(tmp.name) / "e.md"
        p.write_text(text, encoding="utf-8")
        return p

    def test_one_group(self):
        status, conf, rows, groups = derive(self.write(HEADER + ROW))
        self.assertEqual((status, conf, rows, groups), ("source_backed", "medium", 1, 1))

    def test_two_groups(self):
        row2 = ROW.replace("book_a", "book_b").replace("evd-x-001", "evd-x-002")
        status, conf, rows, groups = derive(self.write(HEADER + ROW + row2))
        self.assertEqual((status, conf, rows, groups), ("partially_verified", "high", 2, 2))

    def test_missing(self):
        status, conf, rows, groups = derive(Path("/nonexistent/evidence.md"))
        self.assertEqual((status, conf, rows, groups), ("unverified", "low", 0, 0))


if __name__ == "__main__":
    unittest.main()
