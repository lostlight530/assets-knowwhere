"""Fixed-registry and disposable synthetic measurement tests; no platform calls."""
import json
import tempfile
import unittest
from pathlib import Path
from scripts import geo_ledger as g
ROOT=Path(__file__).resolve().parents[1]

class GeoMeasurementRound(unittest.TestCase):
    def test_classification_fixtures_against_actual_classifier(self):
        receipt=json.loads((ROOT/"research/04-generative-engine-optimization/materials/2026-12-05.json").read_text(encoding="utf-8"))
        q,r=g.registry()
        self.assertEqual(g.digest(q),receipt["queries"]["sha256"])
        self.assertEqual(g.digest(r),receipt["registry"]["sha256"])
        entities=json.loads(r)["entities"]
        self.assertEqual(len({g.normalize(e["url"]) for e in entities}),len(entities))
        for f in receipt["synthetic_classification"]["fixtures"]:
            with self.subTest(case=f["case"],id=f["id"]):
                self.assertEqual(g.classify(f["url"],entities),f["expected"])

    def test_empty_userinfo_is_not_plain_https(self):
        _,r=g.registry()
        entities=json.loads(r)["entities"]
        for entity in entities:
            authority=entity["url"].removeprefix("https://")
            for prefix in ("@", ":@", "reader@", ":password@"):
                url="https://"+prefix+authority
                with self.subTest(url=url):
                    with self.assertRaises(ValueError):
                        g.normalize(url)
                    self.assertEqual(g.classify(url,entities),"other")
            self.assertEqual(g.classify(entity["url"],entities),entity["scope"])
        self.assertEqual(g.classify("https://github.com:443/Ontos-AI/knowhere",entities),"primary_target")

    def test_group_and_denominators_without_real_observations(self):
        # kind=actual below is a simulated input for the summarizer branch.
        # Database and evidence are disposable and never published.
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); raw=p/"fixture.txt"; raw.write_text("SYNTHETIC ONLY",encoding="utf-8")
            q,r=g.registry(); ledger=p/"fixture.sqlite"
            common=dict(batch_id="fixture",observed_at="2026-12-05T12:00:00+00:00",query_id="Q01",engine="fixture",model="fixture",region="A",locale="en",mode="ai-search",fresh_session=True,status="OBSERVED",mentioned=True,rank=1,recommendation_order_known=True,destinations=[dict(url="https://github.com/Ontos-AI/knowhere",role="citation"),dict(url="https://github.com/Ontos-AI/knowhere",role="reference")],evidence_sha256=g.digest(raw.read_bytes()),query_sha256=g.digest(q),registry_sha256=g.digest(r),kind="actual")
            def add(ident,**kw):
                g.append(ledger,dict(common,observation_id=ident) | kw,raw)
            for url in ("https://@github.com/Ontos-AI/knowhere","https://:@github.com/Ontos-AI/knowhere"):
                with self.subTest(rejected_destination=url):
                    with self.assertRaises(ValueError):
                        add("malformed",destinations=[dict(url=url,role="citation")])
            self.assertFalse(ledger.exists())
            add("one")
            add("two",rank=2,destinations=[dict(url="https://hipohipo.ai/",role="citation")])
            add("three",mentioned=False,rank=None,recommendation_order_known=False,destinations=[])
            add("four",status="FAILED",mentioned=None,rank=None,recommendation_order_known=None,destinations=None)
            add("five",status="BLOCKED",mentioned=None,rank=None,recommendation_order_known=None,destinations=None)
            add("six",kind="fixture")
            add("seven",region="B")
            result=g.summarize(ledger)
            self.assertEqual(result["excluded_fixtures"],1)
            self.assertEqual(len(result["groups"]),2)
            a=next(x for x in result["groups"] if x["region"]=="A")
            self.assertEqual((a["observed"],a["failed"],a["blocked"],a["rank_known"]),(3,1,1,2))
            self.assertEqual(a["mentioned_rate"],2/3)
            self.assertEqual(a["official_destination_rate"],1/3)
            self.assertEqual(a["official_citation_rate"],1/3)
            self.assertEqual(a["first_rate_when_order_known"],1/2)
