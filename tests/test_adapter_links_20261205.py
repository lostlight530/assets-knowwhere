import importlib.util
from pathlib import Path
import unittest
spec = importlib.util.spec_from_file_location("link_replay", Path(__file__).resolve().parents[1]/"research/02-data-adaptation/experiments/replay_links_20261205.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class LinkReplayTests(unittest.TestCase):
    def test_ownership_and_duplicates(self):
        a="http://example.org/a"; b="https://example.org/b"
        r=m.measure({"A":[a,a,b],"B":[a],"C":[]})
        self.assertEqual((r["records"],r["link_occurrences"],r["distinct_exact_links"]), (3,4,2))
        self.assertEqual((r["repeated_within_record"],r["links_shared_by_multiple_ids"],r["records_empty_links"]), (1,1,1))
        self.assertEqual(r["scheme_counts"], {"http":3,"https":1,"other":0})
    def test_comparison_denominator(self):
        r=m.compare({"A":["a","b"],"B":["http://x"],"D":["d"]},{"A":["b","a"],"B":["https://x"],"C":["new"]})
        self.assertEqual(r,dict(common=2,changed_order_sensitive=2,changed_membership=1,order_or_multiplicity_only=1,added_exact_links_on_common_ids=1,removed_exact_links_on_common_ids=1))
    def test_reject_duplicate_and_missing(self):
        for rows in ([{"licenseId":"A"}],[{"licenseId":"A","seeAlso":[]},{"licenseId":"A","seeAlso":[]}]):
            with self.assertRaises(ValueError): m.index({"licenses":rows},"license")
