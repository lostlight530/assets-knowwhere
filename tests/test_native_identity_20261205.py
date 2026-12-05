"""Synthetic identity boundaries; not an RDF parser or canonicalizer."""
import tempfile
import unittest
from pathlib import Path
from knowledge_assets.assets import AssetStore, AssetError

class NativeIdentityRound(unittest.TestCase):
    def test_graph_shape_counterexamples(self):
        triple = ("s", "p", "o")
        self.assertEqual(len({triple, triple}), 1)
        self.assertEqual(len({("source-a", "b0"), ("source-b", "b0")}), 2)
        self.assertNotEqual(("01", "integer"), ("1", "integer"))
        self.assertEqual(len({("g1", *triple), ("g2", *triple)}), 2)

    def test_source_and_history_identity(self):
        with tempfile.TemporaryDirectory() as d:
            s = AssetStore(Path(d) / "assets.sqlite")
            a = s.prepare("n", "asset", title="Identity", text="identity", source="urn:source:a")
            b = s.prepare("n", "asset", title="Identity", text="identity", source="urn:source:b")
            self.assertNotEqual(a, b)
            s.activate("n", "asset", a, expected_generation=0)
            self.assertEqual(s.search("n", "identity")[0]["citation"]["revision"], a)
            with self.assertRaises(AssetError):
                s.activate("n", "asset", b, expected_generation=0)
            s.activate("n", "asset", b, expected_generation=1)
            self.assertEqual(s.read("n", "asset", a)["source"], "urn:source:a")
            s.archive("n", "asset", expected_generation=2)
            self.assertEqual(s.search("n", "identity"), [])
            self.assertEqual(s.read("n", "asset", b)["source"], "urn:source:b")
