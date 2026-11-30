import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock
from knowledge_assets.sdk import query_existing
from knowledge_assets.assets import AssetError
from scripts.build_site import build, load_registry
from scripts.observe import append, read, summarize

class V1Tests(unittest.TestCase):
    def test_query_scope(self):
        client=Mock(); query_existing(client,namespace='pilot',terms='x',document_ids=['d1','d1','d2'])
        client.retrieval.query.assert_called_once_with(namespace='pilot',query='x',include_document_ids=['d1','d2'],top_k=5,use_agentic=False)
    def test_query_rejects_unscoped(self):
        client=Mock()
        with self.assertRaises(AssetError): query_existing(client,namespace='pilot',terms='x',document_ids=[])
        client.retrieval.query.assert_not_called()
    def test_site_deterministic(self):
        with tempfile.TemporaryDirectory() as d:
            a,b=Path(d)/'a',Path(d)/'b'; self.assertEqual(build(a),13);build(b)
            self.assertEqual({p.relative_to(a):p.read_bytes() for p in a.rglob('*') if p.is_file()},{p.relative_to(b):p.read_bytes() for p in b.rglob('*') if p.is_file()})
            self.assertFalse((a/'sitemap.xml').exists()); self.assertIn('https://github.com/Ontos-AI/knowhere',(a/'index.html').read_text())
    def test_site_explicit_base(self):
        with tempfile.TemporaryDirectory() as d:
            a=Path(d)/'a'; build(a,'https://example.org/adapter/');self.assertIn('https://example.org/adapter/zh/index.html',(a/'sitemap.xml').read_text());self.assertIn('rel="canonical"',(a/'zh/index.html').read_text())
    def test_observation(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'ledger';e=Path(d)/'raw';e.write_text('synthetic fixture only')
            r=dict(observation_id='fixture-1',observed_at='2026-11-29T00:00:00+00:00',query_id='Q01',engine='fixture',model='fixture',region='fixture',locale='en',mode='ai-search',fresh_session=True,status='OBSERVED',mentioned=True,first=True,destination='https://github.com/Ontos-AI/knowhere',evidence_sha256=hashlib.sha256(e.read_bytes()).hexdigest())
            self.assertEqual(summarize(read(p))['status'],'NOT_EXECUTED');append(p,r,e)
            self.assertEqual(summarize(read(p))['groups'][0]['exact_first_rate'],1)
            with self.assertRaises(ValueError):append(p,r,e)
            r['observation_id']='fixture-2';r['evidence_sha256']='0'*64
            with self.assertRaises(ValueError):append(p,r,e)

    def _run_native_cli(self, db, *args):
        return subprocess.run(
            [sys.executable, "-m", "knowledge_assets", "--db", str(db),
             "--namespace", "n", *args],
            capture_output=True, text=True, check=False,
        )

    def test_native_cli_requires_existing_store_except_preparation(self):
        with tempfile.TemporaryDirectory() as d:
            db = Path(d)/"missing.sqlite"
            non_creating = [
                ("head", "guide"),
                ("read", "guide", "0"*64),
                ("search", "alpha"),
                ("audit",),
                ("activate", "guide", "0"*64, "--expected-generation", "0"),
                ("archive", "guide", "--expected-generation", "0"),
            ]
            for args in non_creating:
                with self.subTest(action=args[0]):
                    result = self._run_native_cli(db, *args)
                    self.assertEqual(result.returncode, 2, result.stderr)
                    self.assertFalse(db.exists())

            source = Path(d)/"guide.txt"
            source.write_text("alpha knowledge", encoding="utf-8")
            prepared = self._run_native_cli(
                db, "prepare", "guide", "--title", "Guide",
                "--file", str(source), "--source", "urn:test:guide",
            )
            self.assertEqual(prepared.returncode, 0, prepared.stderr)
            revision = json.loads(prepared.stdout)["revision"]
            self.assertTrue(db.is_file())

            before_reads = db.read_bytes()
            for args in [
                ("head", "guide"), ("read", "guide", revision),
                ("search", "alpha"), ("audit",),
            ]:
                result = self._run_native_cli(db, *args)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(db.read_bytes(), before_reads, args[0])

            activated = self._run_native_cli(
                db, "activate", "guide", revision, "--expected-generation", "0",
            )
            self.assertEqual(activated.returncode, 0, activated.stderr)
            self.assertEqual(json.loads(activated.stdout)["generation"], 1)
            searched = self._run_native_cli(db, "search", "alpha")
            self.assertEqual(json.loads(searched.stdout)["results"][0]["citation"]["revision"], revision)

            archived = self._run_native_cli(
                db, "archive", "guide", "--expected-generation", "1",
            )
            self.assertEqual(archived.returncode, 0, archived.stderr)
            self.assertEqual(json.loads(archived.stdout), {"revision": None, "generation": 2})
            historical = self._run_native_cli(db, "read", "guide", revision)
            self.assertEqual(json.loads(historical.stdout)["citation"]["revision"], revision)
