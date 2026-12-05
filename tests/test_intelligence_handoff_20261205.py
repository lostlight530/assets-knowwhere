"""Regression for independent Area 05 consumer fixtures."""
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "handoff_replay", ROOT / "research/05-audience-competitive-intelligence/experiments/replay_handoff_20261205.py"
)
REPLAY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(REPLAY)


class HandoffResearchTests(unittest.TestCase):
    def test_committed_fixtures(self):
        rows = REPLAY.replay()
        self.assertEqual(len(rows), 28)
        for row in rows:
            with self.subTest(operation=row["operation"], case=row["id"]):
                self.assertTrue(row["matched"], row)

    def test_fixture_receipt_and_scope(self):
        data = json.loads(REPLAY.FIXTURES.read_text(encoding="utf-8"))
        receipt = data["fixture_execution"]
        self.assertEqual(receipt["case_count"], len(receipt["fixtures"]))
        self.assertEqual(receipt["matched_count"], receipt["case_count"])
        self.assertEqual(data["live_service"], "NOT_EXECUTED")
        self.assertEqual(data["market_prevalence"], "NOT_MEASURED")
        self.assertEqual(len({s["id"] for s in data["sources"]}), 6)
        for source in data["sources"]:
            if source["type"] == "pinned_source":
                self.assertEqual(len(source["commit"]), 40)
                self.assertEqual(len(source["blob_sha"]), 40)

    def test_independent_boundary_checks(self):
        self.assertEqual(REPLAY.stitch([{"index": 0, "count": 1, "offset": 0, "text": ""}]), "")
        self.assertFalse(REPLAY.identity({"expected": ["a", "b", "c", "d"], "actual": ["a", "b", "c"]}))
        self.assertEqual(REPLAY.page_index({"ref": {"page": 1}, "count": 3}), {"error": "page"})


if __name__ == "__main__":
    unittest.main()
